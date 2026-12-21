# CPTA Consistency Check

整合性チェック手順。

1. `python3 scripts/check.py` を実行する。
2. READMEのファイル一覧と実ファイルの差分を確認する。
3. referencesの状態遷移・NGルールと `src/` の実装差分を確認する。
4. 未決事項をコードで勝手に決定していないか確認する。
5. 実在顧問先情報・マイナンバー・秘密情報が含まれていないか確認する。
