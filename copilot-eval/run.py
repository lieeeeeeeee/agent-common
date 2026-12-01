#!/usr/bin/env python3
import argparse
import json
import os
import re
import subprocess
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parent
VARIANTS = ("current", "output-only", "review-once")
CASES = ("shorten", "missed-constraint")
SKILL = Path("skills/goal-first-prompt-designer/SKILL.md")


def prepare(workspace, case, variant, common, skill):
    workspace.mkdir(parents=True)
    subprocess.run(
        ["git", "init", "-q", "--template="],
        cwd=workspace, env=isolated_env(), check=True,
    )
    if case == "missed-constraint" and variant != "current":
        name = "common-0.4.md"
        rule = (ROOT / "variants/output-only" / name).read_text().strip()
        if variant == "review-once":
            rule += " " + (ROOT / "variants/review-once" / name).read_text().strip()
        common, count = re.subn(r"^0\.4\. .*$", lambda _: rule, common, flags=re.MULTILINE)
        if count != 1:
            raise ValueError("common.md に 0.4 が1件必要")
    (workspace / "common.md").write_text(common)
    includes = ["@common.md"]

    if case == "shorten":
        if variant != "current":
            header, boundary, _ = skill.partition("\n---\n")
            if not boundary or not header.startswith("---\n"):
                raise ValueError("SKILL.md の frontmatter が見つからない")
            name = "goal-first-prompt-designer.md"
            skill = header + boundary + "\n" + (ROOT / "variants/output-only" / name).read_text()
            if variant == "review-once":
                skill += "\n" + (ROOT / "variants/review-once" / name).read_text()
        (workspace / SKILL).parent.mkdir(parents=True)
        (workspace / SKILL).write_text(skill)
        includes.append(f"@{SKILL.as_posix()}")
    (workspace / "AGENTS.md").write_text("\n".join(includes) + "\n")


def isolated_env():
    env = {
        key: value for key, value in os.environ.items()
        if not key.startswith(("COPILOT_", "GIT_")) or key == "COPILOT_GITHUB_TOKEN"
    }
    env.update(
        COPILOT_AUTO_UPDATE="false",
        COPILOT_DISABLE_LOGIN_SHELL_ENV="true",
        COPILOT_PLUGIN_DIR_ONLY="true",
        GIT_CONFIG_GLOBAL=os.devnull,
        GIT_CONFIG_NOSYSTEM="1",
    )
    return env


def call(args, workspace, env, timeout):
    return subprocess.run(
        ["copilot", "--no-auto-update", *args], cwd=workspace, env=env,
        stdin=subprocess.DEVNULL, capture_output=True, encoding="utf-8", timeout=timeout,
    )


def run_variant(directory, model, prompt, cache, timeout):
    workspace = directory / "workspace"
    env = isolated_env()
    try:
        with tempfile.TemporaryDirectory(prefix="copilot-eval-state-") as state:
            env.update(COPILOT_HOME=state, COPILOT_CACHE_HOME=str(cache))
            instructions = call(["instruction", "list", "--json"], workspace, env, timeout)
            if instructions.returncode:
                raise ValueError(instructions.stderr or instructions.stdout)
            sources = json.loads(instructions.stdout)
            (directory / "instructions.json").write_text(instructions.stdout)
            if len(sources) != 1 or sources[0].get("sourcePath") != "AGENTS.md":
                raise ValueError("AGENTS.md 以外の指示が検出されたか、AGENTS.md を読めなかった")

            started = time.monotonic()
            result = call([
                "--trust-folder", "--sync-session=off", "--disable-builtin-mcps",
                "--disallow-temp-dir", "--available-tools=", "--no-ask-user",
                "--deny-tool=read", "--deny-tool=write", "--deny-tool=shell",
                "--deny-tool=url", "--deny-tool=memory",
                "--stream=off", "--output-format=json", "--model", model, "-p", prompt,
            ], workspace, env, timeout)
            events = [json.loads(line) for line in result.stdout.splitlines() if line.strip()]
            if result.returncode:
                errors = [
                    event["data"].get("message", "")
                    for event in events if event.get("type") == "session.error"
                ]
                raise ValueError("\n".join(filter(None, [result.stderr.strip(), *errors]))
                                 or f"Copilot の終了コード {result.returncode}")
            messages = [event["data"] for event in events if event.get("type") == "assistant.message"]
            if (any(event.get("type") == "tool.execution_start" for event in events)
                    or any(message.get("toolRequests") for message in messages)):
                raise ValueError("ツールの利用が検出されたため比較対象から除外")

            answer = "\n\n".join(m.get("content", "").strip() for m in messages if m.get("content"))
            if not answer.strip():
                raise ValueError("Copilot の応答が空")
            reported_models = sorted({m["model"] for m in messages if m.get("model")})
            (directory / "response.md").write_text(answer + "\n")
            return {
                "response": answer, "chars": len(answer), "models": reported_models,
                "seconds": round(time.monotonic() - started, 1),
            }
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        (directory / "error.txt").write_text(str(error) + "\n")
        return {"error": str(error)}


def main():
    parser = argparse.ArgumentParser(description="Copilot CLI で指示の差を比較する")
    parser.add_argument("--model", action="append", help="モデルID。複数指定可")
    parser.add_argument("--case", choices=CASES, action="append", help="比較ケース。省略時は全件")
    parser.add_argument("--prepare-only", action="store_true", help="比較用ディレクトリを作る")
    parser.add_argument("--jobs", type=int, default=3, help="同時実行数")
    parser.add_argument("--timeout", type=int, default=120, help="Copilot コマンドごとの秒数")
    args = parser.parse_args()
    if args.jobs < 1 or args.timeout < 1:
        parser.error("--jobs と --timeout は正の整数")
    if not args.model and not args.prepare_only:
        parser.error("--model で比較するモデルIDを指定")
    models = list(dict.fromkeys(args.model or ["prepared"]))
    if any(not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]*", model)
           or model.lower() == "auto" for model in models):
        parser.error("--model には Auto 以外の Copilot のモデルIDを指定")
    cases = tuple(dict.fromkeys(args.case or CASES))

    common = (ROOT.parent / "common.md").read_text()
    skill = (ROOT.parent / SKILL).read_text()
    runs = ROOT / "runs"
    runs.mkdir(exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S-")
    run = Path(tempfile.mkdtemp(prefix=stamp, dir=runs))
    print(run, flush=True)
    prompts = {}
    directories = {}
    for case in cases:
        path = ROOT / "cases" / case
        prompts[case] = (path / "prompt.md").read_text()
        for model in models:
            case_dir = run / model / case
            for variant in VARIANTS:
                directory = case_dir / variant
                prepare(directory / "workspace", case, variant, common, skill)
                directories[model, case, variant] = directory
            (case_dir / "prompt.md").write_text(prompts[case])
            (case_dir / "rubric.md").write_text((path / "rubric.md").read_text())
    if args.prepare_only:
        return 0

    with tempfile.TemporaryDirectory(prefix="copilot-eval-cache-") as cache_dir:
        cache = Path(cache_dir) / "cache"
        first_workspace = next(iter(directories.values())) / "workspace"
        env = isolated_env()
        env.update(COPILOT_HOME=str(Path(cache_dir) / "state"), COPILOT_CACHE_HOME=str(cache))
        version = call(["--version"], first_workspace, env, args.timeout)
        if version.returncode:
            raise SystemExit(version.stderr or version.stdout or "Copilot CLI の起動に失敗")

        failed = False
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            futures = {
                key: pool.submit(run_variant, directory, key[0], prompts[key[1]], cache, args.timeout)
                for key, directory in directories.items()
            }
            with (run / "comparison.md").open("w", encoding="utf-8") as report:
                report.write(f"# Copilot CLI 出力比較\n\n{version.stdout.splitlines()[0]}\n")
                report.flush()
                for (model, case, variant), future in futures.items():
                    result = future.result()
                    print(f"{model} / {case} / {variant} "
                          f"{'失敗' if 'error' in result else '完了'}", flush=True)
                    report.write(f"\n## {model} / {case} / {variant}\n\n")
                    if "error" in result:
                        failed = True
                        report.write(f"実行失敗\n\n{result['error']}\n")
                    else:
                        reported = ", ".join(result["models"]) or "モデル名の報告なし"
                        report.write(f"{reported} ・ {result['chars']}文字 ・ {result['seconds']}秒\n\n")
                        report.write(result["response"] + "\n")
                    report.flush()
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
