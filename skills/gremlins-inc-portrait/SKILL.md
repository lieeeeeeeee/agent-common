---
name: gremlins-inc-portrait
description: "Gremlins, Inc. (グレムリンズインク) に追加する新キャラの肖像を ChatGPT で生成するため、キャラの特徴を考え、プロンプトと添付する参照画像を出す。グレムリンズインクの新キャラの画像・プロンプトを頼まれたときに使う。"
---

# グレムリンズインクの新キャラの肖像

ユーザーは、出力されたプロンプトと参照画像を ChatGPT に貼って生成する。

## 世界観

- 懐中時計の中にある、ぜんまい仕掛けの小さな町。銀行・カジノ・刑務所・裁判所・市場・工場・役所のほか、地獄やアストラル界もある
- 住人のグレムリンは、金・権力・名声を争う腐敗した資本家。賄賂・嘘の公約・盗み・逮捕・ゆすりで出し抜き合い、壮大な機械工事で名声を得る
- キャラは、ヴィクトリア朝の職業や身分を皮肉った戯画

## 参照画像

`refs/` に既存キャラの正方形の肖像がある。服と無地の背景にキャラカラーが使われている。

| ファイル | キャラカラー | 見た目 | 顔のシルエット | 参照に使えるか |
| --- | --- | --- | --- | --- |
| `blue-hat-sideburns.jpg` | 青 | 紺の帽子、黄色いもみあげ、紺の上着 | 団子鼻、下に長く垂れたあご | 使える |
| `green-goggles.jpg` | 深緑 | ゴーグルと望遠鏡の付いた帽子 | 面長、団子鼻、下に長く垂れたあご | 使える |
| `gray-wig-mortarboard.jpg` | 灰色 | 白い巻き毛のかつら、角帽、緑のレンズの丸眼鏡 | 鉤鼻、角ばったあご | 使える |
| `olive-explorer.jpg` | オリーブ | ピスヘルメット、丸眼鏡、白い口ひげとあごひげ、黄土色のスカーフ | 丸顔、ふくらんだ頬 | 予備 |
| `lime-helmet-bottles.jpg` | 黄緑 | 瓶の付いたヘルメット、担いだ武器 | 張り出した眉、尖ったあご | 予備。腕と持ち物の位置の参考 |
| `red-bowler-closeup.jpg` | 赤 | 黒い山高帽、目の周りが黒い | 張り出した眉、太く垂れた鼻 | 使わない。アップすぎて傾きが強い |
| `cream-monocle.jpg` | クリーム | 白い帽子、モノクル、金の指輪 | 横に広く平たい顔 | 使わない。つばで顔が隠れる |
| `purple-top-hat.jpg` | 赤紫 | 灰色のシルクハット、紫の上着、頬杖 | 上を向いた鼻、横に広い口 | 使わない。顔がゆがむポーズ |
| `charcoal-balaclava.jpg` | 濃い灰色 | 黒い覆面 | くちばしのように長い鼻 | 使わない。顔が隠れる |
| `brown-profile.jpg` | 茶 | 真横向き、金の眼鏡 | 長い鼻と突き出たあごの三日月形 | 使わない。真横向き |

## 進め方

1. キャラの特徴を決める。胸から上の構図で両腕を見せる。ユーザーが決めた名前・キャラカラー・役割は守り、ほかは次を満たすように考える
   - ひと目で分かる大きな形の特徴を、キャラ性を表すのに要る分だけ使う。既存キャラは、帽子などのかぶり物と顔のシルエットに1〜2個足す程度。模様・傷み・質感・小さな装身具などの細部は使わない
   - 職業や身分が、服装・表情・持ち物で分かる
   - 帽子・髪型・服・小物が、その職業や身分のヴィクトリア朝での定番
   - 原則として、職業や身分を表す物を1つ胸の前に持たせ、持つ手と持ち物全体を画面に収める
   - ヴィクトリア朝の観相学を手がかりに、グレムリンらしさを保ったまま鼻・頬などの部位の形を誇張し、職業や性格を表す。下あごの張り出しと尖ったあご先は共通とする
   - 腐敗した資本家らしい皮肉やずるさ
   - 頭部に帽子などを着け、その形・小物・顔のシルエットが既存キャラと重ならない
   - 色の指定がなければ、通常マップで同じ出発地点の既存キャラの色を使う。該当がなければ参照画像の表の「キャラカラー」列から1色を選ぶ。キャラカラーは服に使う
2. プロンプトを書く。
3. 参照画像を3枚選ぶ。使える画像から、新キャラと頭部・顔のシルエット・小物・職業の重なるものを予備と入れ替える。腕と持ち物の位置を伝えるときは、手と持ち物が見える予備を使う。キャラカラーはプロンプトで指定するので、色で選ばない。

## プロンプトの形式

英語で書く。種族は参照画像に合わせ、構図と背景には下の指定を使う。持ち物がない場合は `Holding` の文を省く。

```
new portrait in the same series as the attached images, <頭部>, <鼻・頬などの形>, <キャラカラーの服>, <表情>

Chest-up framing. Both arms visible.
Holding <持ち物> at chest height, with the hand and the entire item in frame.
PNG with a transparent background (alpha channel).

Massively jutting lower jaw. Pointed chin. Ivory skin.
Subtle facial expression.

Rough draft, rough pen sketch. Thin linework, fine lines.
Varied detail density.
High contrast.
Simplified details, minimal detail rendering, restrained detail, restrained rendering, simplified rendering

Watercolor coloring. High color balance.

No global color cast, no sepia color, no pale colors.
No gloss, no photorealism.
No extraneous text, symbols or decorations. No additional props.
```

- 特徴は、それを表す定着した服飾・美術の用語や色名で書く
- 薄い笑みを浮かべるキャラの表情には `faint smirk` を使う
- 「gremlin」や、参照画像の特徴を連想させる職業名は書かず、服装・持ち物で伝える

## 出力

次の順に返す。

1. キャラの特徴: 特徴と理由の表
2. プロンプト: コードブロック
3. 添付画像: `refs/` の3枚の絶対パス
4. 未確認点: 生成で崩れそうな特徴と、そのとき変える記述

生成結果との差を言われたら、image-prompt-designer に従って修正版を出す。
