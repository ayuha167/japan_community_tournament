# 更新ログ（Log）

## 2026-12-24 — 初版構築・初期インジェスト＆追加リサーチ

- **ハーネス構築**: LLM Wiki 3層構造（`raw/`・`wiki/`・`schema/`）および `AGENTS.md` を整備。
- **一次ソース保存**: Google Docs「2026年アユハ伯爵領表彰」を `raw/sources/2026-google-doc-seed.md` に不変ソースとして保存。
- **定義策定**: [`wiki/definition.md`](definition.md) にコミュニティ大会の定義・境界事例の収録方針・5区分の運営母体ラベルを明文化。
- **既存リスト整理**: 一次ソースの全大会を11ジャンルに再分類し、1大会1ファイル形式で展開。
  - 元メモでスマブラ欄に記載されていた「スプゴー（SplashGo!）」をスプラトゥーンジャンルへ補正。
  - 企業・プロチーム主催（CRカップ、にじさんじQUADRA BATTLE、SHG CUP、TOPANGA等）は削除せず `企業・プロチーム関連` ラベルを付与して区別。
- **追加収集（未掲載ジャンル・既存ジャンル掘り起こし）**:
  - 格闘ゲーム（鉄拳8: Tatakai Tuesday, BG Cup TWT DOJO, BREAKING FIST / GBVSR: LAGLESSカップ）
  - スプラトゥーン3（Ink Paradise!, Salmon Party!）
  - ポケモン（EXTREME, 委員会オフ, 地域対戦オフ群）
  - FPS（Apex Legends: LIMIT BREAK杯, INZONE Community Cup, CRカップ）
  - カードゲーム（ポケモンカード自主大会群, にじさんじ遊戯王祭2026）
  - 音ゲー（ほわいと杯2026 -OFFLINE-, TANIGUCHI CUP -谷口杯-）
  - レース・アクション（MKWC2026, KOBE Rally 2026）
  - パズル・パーティ（NINJACUP, 京都大学NFぷよぷよ通大会）
- **現在合計**: 11ジャンル・90件。

## 2026-12-24 — リポジトリ改名・年別構造（2025 / 2026 / 2027）への再編

- リポジトリ名を `2026_community_tournament` から `japan_community_tournament` へ改名。
- `wiki/years/<year>/genres/<genre>/` 構造へ再編し、2025年・2026年・2027年の3年分を同一規則で整備。
  - **2025年**: 11ジャンル構造を作成し、主要継続シリーズ・代表大会10件を初期収録。
  - **2026年**: 既存の11ジャンル・90件を `wiki/years/2026/` へ移行。
  - **2027年**: 11ジャンル構造を作成し、2027年3月開催予定の「Fighters Crossover 全国大会 #03 決勝」を収録。

## 2026-12-24 — start.gg / Tonamel からのスマブラ・格闘ゲーム追加収集

- **start.gg（スマブラSP）**: スマバトSP（第68回）、マエスマ'TOP #2 / GRAND WARS、グランドスラム（愛知）、growup（愛知）、極冠（北海道）、雷影杯（神奈川）の6件を追加。篝火 #16（11/21-22）とウメブラSP13（9/20-21）の日程を補完。
- **Tonamel / start.gg（格闘ゲーム）**: OURSSHIP CUP、酒場杯、スライムCUP（スト6）、火の鉄拳交流杯、THROW the SPARK、SHO拳カップ、MASTERCUP TRY TOKYO 2026（鉄拳8）、RISING FIELD、大将杯、ナルガ杯（GBVSR）の10件を追加。
- **2026年合計**: 106件。

## 2026-12-24 — start.gg 公式 GraphQL API からの一括取り込み（2025 / 2026 / 2027）

- `scripts/fetch_startgg.py` により `countryCode: "JP"` の大会データを取得し、`raw/sources/startgg-jp-{2025,2026,2027}.json` に保存。
- `scripts/ingest_startgg.py` によりジャンル自動判定・1大会1ファイルで取り込み、全インデックスを再生成。
  - 2025年: +97件（合計 107件）
  - 2026年: +190件（合計 296件）
  - 2027年: +34件（合計 35件）

## 2026-12-24 — エターナルリターン追加＆Fighters Crossover各地分割

- **エターナルリターン（MOBA）**: 2025年2件（コーチング杯、Masters CUP : JAPAN）・2026年3件（ようこそルミア島へ！！、コミュニティカスタム・リーグ戦、ER JAPAN CHAMPIONSHIP）を追加。
- **Fighters Crossover 各地分割（格闘ゲーム）**: まとめページを廃止し、2025年・2026年ともに秋葉原・京都・長野・高知・徳島・金沢の6拠点をそれぞれ独立した大会ページとして分割保管。
- **最新合計**: 2025年=114件 / 2026年=304件 / 2027年=35件。

## 2026-12-24 — TAIYORO・イカナカマ3・ぷよぷよキャンプ・ポケモンオフ横断追加

- TAIYORO（GRAPHT CUP 2026, 駒場杯2026, デザームカップ, 豊スタカップ, かぼカップ）、イカナカマ3（AREA CUP Live!, もちっぷる杯, ちゃんうめ杯, リトっぷる杯）、ぷよぷよキャンプ（静岡ワールド対戦会, 九頭龍杯, IPS対戦会, 新宿スポラン対戦会, 飛車ぷよ！, ナイスミドル限定大会）、ポケモンオフ（めーオフ, JECオフ, さんポケオフ会）の計 **18件** を2026年Wikiへ追加。
- **最新合計**: 2025年=114件 / 2026年=322件 / 2027年=35件。

## 2026-12-24 — 大会開催ガイドラインまとめ（`wiki/guidelines.md`）の作成

- 2026年に発表・大幅改定された主要ガイドライン（ポケモン『Pokémon Champions』、カプコン『スト6』等、Riot Games『VALORANT』、Ubisoft『R6S』）を整理。
- 過去の主要ガイドライン（任天堂、JeSU、SNK、Cygames/Shadowverse、Blizzard/Overwatch、Psyonix/Rocket League、Valve/Counter-Strike）もあわせて `wiki/guidelines.md` に統合し、`README.md` および `wiki/index.md` からリンク。
