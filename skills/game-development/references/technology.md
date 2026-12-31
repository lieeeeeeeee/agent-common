# 技術選定と実装例

作品固有の遊びと操作感に開発時間を使う。
汎用処理は既存の実装を生かせるか調べる。

## 何を再利用するか

対象の場面で欲しい挙動を、現行の技術構成に照らす。
エンジン標準機能や導入済みの依存関係で足りるか。
足りない場合は、小さな自作と外部実装を比べる。
互換性、処理負荷、保守性、配布サイズが判断材料になる。
候補を試すなら [同じ場面での比較](playtesting.md) が役に立つ。

水上バイクのレースなら、海面描画や衝突は流用できる。
波に乗る感覚やドリフトの応答は作品の魅力を左右する。
物理演算の精度と、操作して楽しい挙動は別々に比べる。

## Webゲーム向けの候補

[路遥の投稿](https://x.com/JamesDa55049936/status/2138417351460864376) をもとにした参考一覧。
ライブラリと実装を読むための作例を含む。
用途と対応状況は採用時に対象版の公式資料で確かめる。
コードと素材それぞれのライセンスを確認する。
商用利用、再配布、表示義務も対象に含める。
LYGIAは [利用条件](https://github.com/patriciogonzalezvivo/lygia/blob/main/LICENSE.md) の試用範囲に注意する。

| 領域 | GitHub | 用途 |
|---|---|---|
| 描画 | [postprocessing](https://github.com/pmndrs/postprocessing) | Three.jsのブルーム・被写界深度・色調補正 |
| 描画 | [LYGIA](https://github.com/patriciogonzalezvivo/lygia) | 水面・光・材質のシェーダー。商用条件に注意 |
| 描画 | [00GameDevs VFX](https://github.com/00vchannel/00GameDevs-VFX-Library) | Three.js向けの爆発・雷・魔法演出 |
| 描画 | [WebGL Fluid Simulation](https://github.com/PavelDoGreat/WebGL-Fluid-Simulation) | 煙やインクのような流れの実装例 |
| マップ | [WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse) | 見本や隣接規則からタイルを配置する実装例 |
| マップ | [EZ-Tree](https://github.com/dgreenheck/ez-tree) | Three.jsで樹木を自動生成 |
| マップ | [Procedural Terrains](https://github.com/ZyFou/ProceduralTerrains) | 山や起伏のある地形を生成 |
| 背景 | [Spark](https://github.com/sparkjsdev/spark) | 3D Gaussian Splattingによる描画 |
| 基盤 | [Three.js](https://github.com/mrdoob/three.js) | ブラウザ向け3D描画 |
| 基盤 | [Babylon.js](https://github.com/BabylonJS/Babylon.js) | 3Dゲーム向け統合エンジン |
| 基盤 | [PlayCanvas](https://github.com/playcanvas/engine) | WebGL 2・WebGPU対応の描画エンジン |
| 基盤 | [LittleJS](https://github.com/KilledByAPixel/LittleJS) | 横スクロールなどの軽量な2Dゲーム |
| 実装例 | [Q1K3](https://github.com/phoboslab/q1k3) | 小規模な一人称シューティングの設計参考 |
| 物理 | [Rapier](https://github.com/dimforge/rapier) | 2D・3Dの剛体、重力、衝突判定 |
| カメラ | [camera-controls](https://github.com/yomotsu/camera-controls) | Three.jsでの視点移動・ズームの補間 |
| 効果音 | [ZzFX](https://github.com/KilledByAPixel/ZzFX) | ジャンプ音や衝突音の合成 |
| UI | [Anime.js](https://github.com/juliangarnier/anime) | HPゲージやメニューのアニメーション |
| 入力 | [nipplejs](https://github.com/yoannmoinet/nipplejs) | タッチ用仮想スティック |
| 通信 | [Trystero](https://github.com/dmotz/trystero) | ブラウザ間のP2P通信 |
| 配布 | [vite-plugin-singlefile](https://github.com/richardtallent/vite-plugin-singlefile) | ViteでJS・CSSをHTMLに埋め込む。外部アセットの残存を確認 |
