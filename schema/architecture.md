# Architecture — 2026 日本コミュニティ大会 LLM Wiki

本リポジトリは [Andrej Karpathy の LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) の設計思想に基づき、2026年に日本で開催されたゲームのコミュニティ大会を構造化・蓄積するためのハーネスです。

## 3層アーキテクチャ

1. **Raw Sources (`raw/`) — 不変の一次ソース**
   - 初期の調査メモやGoogle Docsからの取り込みデータ（`raw/sources/`）をそのまま保持する。
2. **The Wiki (`wiki/`) — LLM保守の永続的ナレッジベース**
   - `wiki/definition.md`: コミュニティ大会の定義と分類基準。
   - `wiki/genres/<genre>/`: ゲームジャンルを根幹とした大会ページ群（1大会1ファイル）とジャンル別インデックス。
   - `wiki/index.md` / `wiki/log.md`: 全体カタログと時系列更新ログ。
3. **The Schema (`AGENTS.md` + `schema/`) — 段階的ハーネス**
   - テンプレート（`schema/templates/`）と操作別ワークフロー（`schema/workflows/`）を配置し、LLMが一貫した品質で収集・更新できるようにする。
