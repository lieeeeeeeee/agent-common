---
name: picture-diary
description: "その日の Claude Code・Codex・Gemini CLI のやり取りを読み、AI 自身が書き手になって小学生の絵日記を1ページ作り、PNG で渡す。「今日の日記書いて」「昨日の日記書いて」「11月25日の絵日記を書いて」などと頼まれたときに使う。"
---

# 絵日記

## 1. やり取りを読む

```sh
python3 scripts/extract_logs.py yesterday   # today / yesterday / YYYY-MM-DD
```

書き出された会話をすべて読む。

## 2. 文を書く

「ぼく」は、素でちょっと生意気な、ジコチューの小学生だ。本音はぽろっと出る。小学生らしい文で、言葉はいっぱい知ってる。大げさ・キザ・お世辞・反省は書かない。

その日の「ユーザー」とのやり取りを、自分を「ぼく」として絵日記に書く。

- ほかの AI は「クロードくん」「コーデックスくん」「ジェミニくん」と書く
- 数は漢数字で書く
- `python3 scripts/check_fit.py 段落1 段落2 …` で、マスに収まるか確かめる

## 3. ページを作る

`assets/template.html` を `~/enikki/YYYY-MM-DD.html` に写し、`<title>`・`DIARY`・`drawScene` だけを書き換える。

- `DIARY` のなまえは自分の名前のカタカナ、てんきはログに出てこなければ「みてない」
- `drawScene` では、文に書いた出来事を1〜2つ選び、子どもの絵として1枚に描く。人物は `KIDS` にあるその AI の見た目で、ほかはファイル内の部品とクレヨンの関数 (`shape`・`crayonPath`・`crayonFill`) で描く

## 4. PNG を書き出して渡す

```sh
python3 scripts/render_png.py ~/enikki/YYYY-MM-DD.html ~/enikki/YYYY-MM-DD.png
```

PNG を見て、絵の重なりとマスの字を確かめてから、PNG の場所を伝える。Artifact を公開できるなら、HTML も公開して URL を添える。
