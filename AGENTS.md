# AGENTS.md — 2026 日本コミュニティ大会 LLM Wiki Harness

このリポジトリは、Andrej Karpathy の **LLM Wiki** パターンに基づき、**2026年に日本で開催されたゲームのコミュニティ大会**を継続的に収集・構造化・記録するためのナレッジベースです。

## 基本原則（Golden Rules）

1. **`raw/` は不変（Read-Only）**: 一次ソース（初期リスト、メモ、クリップ）は絶対に編集・削除しない。
2. **`wiki/` は LLM が保守する**: 大会ごとの個別ページ、ジャンル別インデックス、定義ドキュメントはすべて `wiki/` 内で継続的に更新する。
3. **ナビゲーションを常に最新化**: `wiki/` に大会やジャンルを追加・変更したら、必ず該当の `wiki/genres/<genre>/index.md`、`wiki/index.md`（全体カタログ）、`wiki/log.md`（時系列ログ）を更新する。
4. **ゲームジャンルを根幹に、1大会1ファイルで記録**: すべての大会は `wiki/genres/<genre>/<slug>.md` に個別ページとして記録する。
5. **境界事例も広く拾い、ラベルで整理する**: 「非公式か公式か」「個人主催か企業主催か」「大会か交流会か」が曖昧なものも排除せず収録し、運営母体区分ラベルで明示する（詳細は [`wiki/definition.md`](wiki/definition.md)）。
6. **段階的コンテキスト読み込み**: 詳細な手順やテンプレートは必要なときだけ `schema/` を参照する。

## ディレクトリ構造とルーティング

| パス | 役割 | 詳細コンテキスト |
| --- | --- | --- |
| `raw/` | **Layer 1: 一次ソース**（元データ・メモ・クリップ） | [`raw/AGENTS.md`](raw/AGENTS.md) |
| `wiki/` | **Layer 2: LLM保守のWiki**（定義・ジャンル別大会ページ） | [`wiki/AGENTS.md`](wiki/AGENTS.md) / [`wiki/index.md`](wiki/index.md) |
| `schema/` | **Layer 3: スキーマ・運用手順・テンプレート** | [`schema/architecture.md`](schema/architecture.md) |

## 操作別ワークフロー（オンデマンド参照）

- **取り込み（Ingest）**: `raw/` やユーザー提供情報から大会ページを作成・更新する → [`schema/workflows/ingest.md`](schema/workflows/ingest.md)
- **掘り起こし（Research）**: 未掲載ジャンルや2026年の新規大会をWeb調査して追加する → [`schema/workflows/research.md`](schema/workflows/research.md)
- **健全性チェック（Lint）**: 重複・リンク漏れ・ラベル不備を点検する → [`schema/workflows/lint.md`](schema/workflows/lint.md)
- **大会テンプレート**: 新規大会ページ作成時の標準フォーマット → [`schema/templates/tournament.md`](schema/templates/tournament.md)
