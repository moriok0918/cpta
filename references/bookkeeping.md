# Bookkeeping

記帳・仕訳候補の仕様。

AIは証憑を読み、勘定科目と税区分の候補、確度、根拠を作る。
確度が閾値未満の候補は人の確認へ回す。確定は税理士または職員の確認後とする。

## 仕訳候補

- documentId
- date
- debitAccount
- creditAccount
- amountYen
- taxCategory
- confidence: 0.0-1.0
- rationale
- status: CANDIDATE / NEEDS_REVIEW / APPROVED / REJECTED
