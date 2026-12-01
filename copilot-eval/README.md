# Copilot CLI で指示を比較する

同じモデル・同じ依頼で、現行の指示、完成物の条件だけ、完成物の条件と見直し1回を比較します。

```sh
python3 copilot-eval/run.py --model gpt-5.3-codex
python3 copilot-eval/run.py --model gpt-5.3-codex --model claude-haiku-4.5 --model gemini-3.8-flash --case shorten
python3 copilot-eval/run.py --prepare-only
```

Python 3、Git、認証済みの GitHub Copilot CLI が必要です。利用できるモデルIDは、Copilot CLI の `/model` で確認できます。`--case` の省略時は、指示文の短縮 (`shorten`) とレビューでの見落とし (`missed-constraint`) の両方を実行します。`--prepare-only` は比較用ディレクトリだけを作ります。

実行先は `runs/<実行>/<モデル>/<ケース>/<案>/workspace/` です。案ごとの Git ルートと空の Copilot 設定で実行し、ローカルの `AGENTS.md` からその案の `common.md` と必要なスキルを読み込みます。指示の検出結果を確認してから、エージェントのツールとセッション同期を無効にして新規セッションを実行します。

`runs/<実行>/comparison.md` で出力を読み比べ、ケースごとの `rubric.md` で判定します。短縮は必須条件と例外が揃った案同士で比べます。各案が読んだ指示と個別の応答も、同じ実行ディレクトリに残ります。

各案は1回の生成で実行します。「見直し1回」の案では、同じ呼び出しの指示に見直しを加えます。
