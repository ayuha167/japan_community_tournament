# wiki/AGENTS.md — Layer 2: Wiki保守規約

- すべての大会は `wiki/years/<year>/genres/<genre>/<slug>.md` に **1大会（または1シリーズ）1ファイル** で記録する。
- ファイル名（`<slug>`）は英小文字・数字・ハイフン（例: `kagaribi.md`, `byoc-wednesday.md`）とする。
- 大会ページは必ず [`schema/templates/tournament.md`](../schema/templates/tournament.md) に準拠したフロントマターとセクションを持つ。
- `wiki/` に変更を加えたら、以下を必ず同期する：
  1. 該当ジャンルの `wiki/years/<year>/genres/<genre>/index.md`
  2. 該当年の `wiki/years/<year>/index.md`
  3. 全体の `wiki/index.md`
  4. 時系列ログ `wiki/log.md`
