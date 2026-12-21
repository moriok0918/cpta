# CPTA

Certified Public Tax Accountant（税理士）事務所のデジタルツイン形式モデル集。
架空の税理士事務所・架空顧問先・架空証憑のみを扱い、実在の顧問先情報には使わない。

文書が仕様と理由付けの正本であり、`src/cpta_model.py` は決定済み範囲の
実行可能中核である。未決事項はコードで勝手に決定せず、各referenceの
未決事項に残す。

## 目的

税理士事務所の業務を、顧問先・証憑・仕訳・月次チェック・承認・証跡の
状態遷移として形式化する。AIは下書きと点検を担い、税理士が判断と
最終確認を担い、承認と証跡が残る形を基本とする。

## 現存ファイル

```text
README.md
.agents/skills/cpta-consistency-check/SKILL.md
references/domain.md
references/office.md
references/client.md
references/bookkeeping.md
references/monthly-check.md
references/tax-return-check.md
references/client-communication.md
references/ai-cloud-guideline.md
references/state-update.md
references/persona.md
references/tax-office-interface.md
references/accounting-software-interface.md
references/workflow.md
references/books-and-statements.md
references/annual-calendar.md
references/tax-reform-interface.md
references/profiles/example-office.json
references/profiles/tax-accountants.json
references/profiles/client-personas.json
references/profiles/example-clients.json
references/profiles/monthly-check-example.json
schemas/office.schema.json
schemas/client.schema.json
schemas/document.schema.json
schemas/journal-entry.schema.json
schemas/monthly-check.schema.json
schemas/approval.schema.json
schemas/audit-log.schema.json
schemas/tax-accountant-persona.schema.json
schemas/client-persona.schema.json
schemas/tax-office-event.schema.json
schemas/standard-journal-entry.schema.json
schemas/account-mapping.schema.json
schemas/accounting-import.schema.json
schemas/journal-book-entry.schema.json
schemas/general-ledger.schema.json
schemas/financial-statements.schema.json
schemas/annual-calendar.schema.json
schemas/tax-reform.schema.json
src/__init__.py
src/cpta_model.py
src/monthly_check.py
src/state_update.py
src/tax_office_interface.py
src/accounting_software_interface.py
src/workflow.py
src/books.py
src/annual_calendar.py
src/tax_reform_interface.py
src/client_ops.py
scripts/check.py
scripts/monthly_check.py
tests/__init__.py
tests/test_model.py
tests/test_monthly_check.py
tests/test_static.py
tests/test_personas.py
tests/test_tax_office_interface.py
tests/test_accounting_software_interface.py
tests/test_workflow.py
tests/test_books.py
tests/test_annual_calendar.py
tests/test_tax_reform_interface.py
```

## 実行方法

```bash
python3 scripts/check.py
python3 scripts/monthly_check.py references/profiles/monthly-check-example.json
```

## コード化した範囲

- 架空事務所・顧問先・証憑・仕訳候補・月次チェック・承認・証跡の型と検証
- 情報分類（マイナンバー／機密／公開・匿名化）とAI利用可否判定
- 月次チェック異常検知（前月比・残高異常・二重計上候補・未処理証憑）
- 税理士承認ゲートを通らない外部送信の禁止
- 顧問先状態・期限・リスクの標準状態更新
- 架空税理士・架空顧客ペルソナと担当関係の検証
- 税務署インターフェース（期限・提出・通知・調査イベント）の状態遷移
- 会計ソフトインターフェース（標準仕訳・科目マッピング・取り込み冪等性・貸借一致）
- エンドツーエンド接続（取り込み→月次チェック→承認ゲート→提出ゲート→証跡）
- 帳簿と財務諸表（仕訳帳→総勘定元帳→補助簿／貸借対照表・損益計算書・キャッシュフロー計算書）
- 年間カレンダーと期限エンジン（繁忙度、個人・法人・中間・法定調書・源泉・相続期限）
- 税制改正インターフェース（大綱・成立・施行、情報源階層、適用判定、事務所確認状態）

## コード化していない範囲

- 税務判断そのもの（条文解釈・申告可否・税額確定）
- 実在の会計ソフト・税務ソフトとの接続
- 実在顧問先データの取り込み
- 料金・顧問契約・請求の商流
- 税務調査対応の実務判断
