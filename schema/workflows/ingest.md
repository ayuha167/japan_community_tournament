# Workflow: Ingest（取り込み）

`raw/` に追加されたソースや、ユーザーから共有された大会情報を `wiki/` に構造化する手順。

1. **ソースの確認**: `raw/sources/` に元データが保存されていることを確認する（なければ先に `raw/sources/` へ保存）。
2. **ジャンル判定**: 対象タイトルから該当する `wiki/genres/<genre>/` を決定する。
3. **重複チェック**: 既存の大会ページと重複していないか `wiki/index.md` で確認する。
4. **大会ページ作成・更新**: [`schema/templates/tournament.md`](../templates/tournament.md) に従い、1大会1ファイルで作成する。
   - 開催時期・主催者・運営母体が不明な場合は空欄にせず `要確認` と明記する。
   - 個人主催か企業主催か曖昧な場合も削除せず、`organizer_type` で区分して収録する。
5. **ナビゲーション更新**: `wiki/genres/<genre>/index.md`、`wiki/index.md`、`wiki/log.md` を更新する。
