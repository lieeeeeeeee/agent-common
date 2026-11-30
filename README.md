# agent-common

Claude Code と Codex で使っている、日本語の Skill と共通規約です。画像生成などに使うプロンプトも置いています。

## Skill

| Skill | できること |
| --- | --- |
| [adr-writing](skills/adr-writing/SKILL.md) | 設計判断を、後から意図を読み取れる ADR にまとめる |
| [explain-before-shorten](skills/explain-before-shorten/SKILL.md) | 日本語の説明を、意味と条件を保って簡潔にする |
| [game-content-writing](skills/game-content-writing/SKILL.md) | ゲーム内の効果・能力・用語・ルールの説明文を作成・検証する |
| [goal-first-prompt-designer](skills/goal-first-prompt-designer/SKILL.md) | AI 向けプロンプトを作成・改善する |
| [image-prompt-designer](skills/image-prompt-designer/SKILL.md) | 最小限の記述から、生成結果を比べて1記述ずつ調整する |
| [learn-from-corrections](skills/learn-from-corrections/SKILL.md) | ユーザー固有の出力・運用条件を整理し、反映先と文案を提案する |
| [picture-diary](skills/picture-diary/SKILL.md) | その日の Claude Code・Codex・Gemini CLI とのやり取りから、AI が小学生の絵日記を書く |
| [session-close](skills/session-close/SKILL.md) | 会話で確定した情報を、既存の文書や Skill へ整理する |

`session-close` は、Skill の作成・更新に skill-creator Skill を使います。

## 導入

使いたい Skill のディレクトリを、ツールごとの Skill ディレクトリへリンクします。

```sh
git clone https://github.com/lieeeeeeeee/agent-common.git
cd agent-common

# Claude Code
mkdir -p ~/.claude/skills
ln -s "$PWD/skills/adr-writing" ~/.claude/skills/adr-writing

# Codex
mkdir -p ~/.codex/skills
ln -s "$PWD/skills/adr-writing" ~/.codex/skills/adr-writing
```

## common.md

作者が全プロジェクトで使っている、AI 向けの規約です。

`~/.claude/CLAUDE.md` や `~/.codex/AGENTS.md` へそのまま置くと既存の設定を置き換えるため、必要な章だけ取り入れてください。第 6 章は作者の好みの口調、第 7 章は作者の環境のファイル配置です。

## ゲームづくり・UIの原則

| 文書 | 適用する作業 |
| --- | --- |
| [game-principles.md](game-principles.md) | ゲームの仕様・効果・演出の設計・変更・レビュー |
| [ui-principles.md](ui-principles.md) | ゲーム・アプリのUI設計・実装・レビュー |

`common.md` から対象の作業時に参照します。各ゲームの `doc/game-principles.md` は、このリポジトリの実体へのシンボリックリンクです。ゲーム固有の軸・仕様・表記は各プロジェクトで管理します。

## プロンプト

| プロンプト | できること |
| --- | --- |
| [illustration](prompts/illustration/) | 画像生成のプロンプトに追加し、AI らしさを抑える |
| [illustration-local-model](prompts/illustration-local-model/) | 画像生成のプロンプトに追加し、AI らしさを抑えたうえで、ローカルモデル風の今どきの絵柄にする |
| [character-spiky-eerie](prompts/character-spiky-eerie/) | キャラクターの中身・ポーズ・背景を指定するプロンプトに追加し、強弱のある黒線と尖ったシルエットで、少し不気味なキャラクターにする |
| [style-keywords](prompts/style-keywords/) | 画像生成のプロンプトに足す絵柄の英語表現を、部品を組み合わせて作る |

illustration を追加した場合の比較です。

| 追加なし | 追加あり |
| --- | --- |
| ![追加なしの動画サムネイル](prompts/illustration/examples/03-before.webp) | ![追加ありの動画サムネイル](prompts/illustration/examples/03-after.webp) |

### その他

| プロンプト | できること |
| --- | --- |
| [background-grainy-glow](prompts/misc/background-grainy-glow/) | 場所・雰囲気・色を指定するプロンプトに追加し、ざらついた筆致で暗がりに光源が光る背景画にする |
| [scrapbook-avatar](prompts/misc/scrapbook-avatar/) | 中の人の写真とアバターの画像に添えて使い、アバターと中の人を1枚のスクラップブックのページにまとめる |
| [dog-line-sticker](prompts/misc/dog-line-sticker/) | 犬の写真に添えて使い、写真の犬をデフォルメしたゆるい手描きのLINEスタンプにする |
| [comedy-flip](prompts/misc/comedy-flip/) | 題材を書き替えて使い、芸人のフリップネタで客に見せる、手描きの線画に色をベタ塗りした一コマ漫画にする |

## ライセンス

[MIT](LICENSE)
