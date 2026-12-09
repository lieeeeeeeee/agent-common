---
name: one-line-drawing
description: "添付された写真や画像から一筆書きの線画を描き、1本の線でできた SVG と、その線を描く過程を収めた BGM 付きの MP4 を渡す。画像を添付して「一筆書きにして」「一筆書きの動画にして」などと頼まれたとき、画像だけを添付してこの skill を呼ばれたときに使う。"
---

# 一筆書きの動画

道具は `~/workspace/python/one-line-drawing` にあり、コマンドはそこで実行する。`.venv` がなければ、先に README の導入を実行する。

## 1. 線画を作る

添付画像のファイルパスを使う。パスが分からなければ、画像ファイルの場所を聞く。出力先の `<名前>` は、画像のファイル名から拡張子を除いたもの。

```sh
./gen-lineart.sh <画像> work/<名前>/lineart.png
```

`FAIL` か `verbatim=False` が出たら、1回だけ作り直す。

## 2. SVG と動画を作る

被写体が建物など、直線と角でできたものなら `--building` を付ける。

```sh
.venv/bin/python main.py work/<名前>/lineart.png --music [--building]
```

## 3. 渡す

動画を `open` で開き、線画・SVG・動画の場所と、動画の長さを伝える。
