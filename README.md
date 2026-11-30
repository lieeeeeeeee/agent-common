# agent-common

Claude Code と Codex で使っている、日本語の Skill・規約・プロンプトです。

## 構成

| 場所 | 内容 |
| --- | --- |
| [skills/](skills/) | Skill。1ディレクトリが1つの Skill |
| [prompts/](prompts/) | 画像生成などに使うプロンプト |
| [common.md](common.md) | 作者が全プロジェクトで使っている、AI 向けの規約 |
| [principles/](principles/) | 作業の種類ごとの原則。`common.md` から作業に応じて参照する |

## 導入

使いたい Skill のディレクトリを、ツールごとの Skill ディレクトリへリンクします。

```sh
git clone https://github.com/lieeeeeeeee/agent-common.git
cd agent-common

# Claude Code
mkdir -p ~/.claude/skills
ln -s "$PWD/skills/<Skill名>" ~/.claude/skills/

# Codex
mkdir -p ~/.codex/skills
ln -s "$PWD/skills/<Skill名>" ~/.codex/skills/
```

`common.md` には、作者の好みの口調や環境のファイル配置も含まれます。`~/.claude/CLAUDE.md` や `~/.codex/AGENTS.md` へそのまま置くと既存の設定を置き換えるため、必要な部分だけ取り入れてください。

## ライセンス

[MIT](LICENSE)
