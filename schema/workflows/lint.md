# Workflow: Lint（健全性チェック）

Wikiの整合性を定期的に点検する手順。

1. **孤立ページチェック**: `wiki/genres/<genre>/` 内のすべての大会ファイルが `wiki/genres/<genre>/index.md` と `wiki/index.md` からリンクされているか確認する。
2. **重複チェック**: 表記ゆれ（例: 英語名と日本語名）による重複ページがないか確認する。
3. **メタデータ確認**: `organizer_type` や `schedule_2026` がテンプレートの語彙に沿っているか確認する。
4. **ログ記録**: 点検結果を `wiki/log.md` に記録する。
