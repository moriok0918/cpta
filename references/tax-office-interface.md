# Tax Office Interface

税務署は内部組織まで再現せず、外部アクターとして境界だけをモデル化する。

## モデル化する範囲

- 申告期限、納付期限、届出期限
- e-Tax等の提出イベント
- 受付完了、エラー、補正依頼
- 税務調査の事前通知、資料提出依頼、日程調整
- 更正、決定、加算税等の通知イベント
- 顧問先と税理士へ届く通知の状態遷移

## モデル化しない範囲

- 税務署内部の組織、人事、調査官の裁量
- 調査対象選定の内部基準
- 税務判断の最終結論
- 実在の税務署・調査官のペルソナ

## イベント

- DEADLINE_APPROACHING
- FILING_SUBMITTED
- FILING_ACCEPTED
- FILING_ERROR
- CORRECTION_REQUESTED
- AUDIT_NOTICE_RECEIVED
- DOCUMENT_REQUEST_RECEIVED
- ASSESSMENT_NOTICE_RECEIVED

## 状態遷移

Filing:
`DRAFT -> APPROVED -> SUBMITTED -> ACCEPTED`
`SUBMITTED -> ERROR -> CORRECTED -> SUBMITTED`

Audit:
`NOTICE_RECEIVED -> SCHEDULING -> DOCUMENTS_REQUESTED -> DOCUMENTS_SUBMITTED -> CLOSED`

提出は税理士承認後とする。AIは提出イベントを単独で発生させない。
