# Domain

架空税理士事務所の業務構造・状態遷移・NGルールの正本。

## 集約

- Office: 架空税理士事務所。人員、役割、承認権限を持つ。
- Client: 架空顧問先。事業年度、業種、月次締め日、担当者、癖を持つ。
- Document: 証憑。領収書、請求書、通帳明細、契約書など。
- JournalEntryCandidate: AIが作る仕訳候補。確定仕訳ではない。
- MonthlyCheck: 月次チェック。異常検知と確認事項の集合。
- Approval: 税理士の承認。外部送信・確定の前提。
- AuditLog: 誰が何をAIへ入れ、何が出て、誰がどう修正したかの証跡。

## 状態遷移

Document:
`RECEIVED -> CLASSIFIED -> EXTRACTED -> CANDIDATE_CREATED -> APPROVED -> FILED`
分類でマイナンバーを含むものは `BLOCKED_MY_NUMBER` へ遷移し、AI処理へ進まない。

MonthlyCheck:
`OPEN -> FINDINGS_CREATED -> CLIENT_QUERY_DRAFTED -> APPROVED -> SENT -> CLOSED`

Approvalなしに `SENT` へ遷移してはならない。

## NGルール

- マイナンバーを含む情報を汎用AI・クラウドAIへ入力しない。
- AI出力を税理士承認なしに顧問先・税務署へ送らない。
- 税理士でない者が税務相談・税務代理・税務書類作成を行わない。
- 実在顧問先の情報をこのリポジトリへ入れない。

## 未決事項

- 会計ソフト別の勘定科目体系の寄せ方
- 消費税課税区分の判定支援範囲
- 顧問先ごとの異常閾値の学習方法
