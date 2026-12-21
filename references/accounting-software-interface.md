# Accounting Software Interface

特定の会計ソフト内部は再現せず、境界インターフェースを形式表現する。
会計ソフトごとの差異はアダプタで吸収し、月次チェックや状態更新は
標準会計データモデルだけを見る。

## 標準会計データモデル

- clientId
- fiscalYear
- period: YYYY-MM
- accountCode / accountName
- subAccountName
- taxCategory
- journalEntryId
- documentId
- debitYen / creditYen
- balanceYen

## 科目マッピング

会計ソフト固有科目から標準科目へ変換する対応表を持つ。
対応先が不明な科目はエラーとして残し、勝手に推測で寄せない。

## 取り込み

- インポート、エクスポート、差分取得を区別する。
- 同じ journalEntryId を二度取り込んでも二重計上にならない冪等性を持つ。
- 取り込み証跡として、時刻、実行者、対象期間、件数、エラーを残す。
- 貸借不一致、期間外、科目不明、税区分不明はエラーにする。

## モデル化しない範囲

- 特定会計ソフトの画面、内部DB、API細部
- 実在顧問先の会計データ
- 会計ソフト側の自動仕訳ロジック
