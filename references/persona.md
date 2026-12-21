# Persona

架空税理士と架空顧客のペルソナ仕様。実在人物・実在顧問先には使わない。

## 架空税理士ペルソナ

- taxAccountantId
- displayName（架空名）
- ageBand
- experienceYears
- specialtyIndustries
- judgmentStyle: CAUTIOUS / EFFICIENCY / CLIENT_CLOSE
- aiAttitude: POSITIVE / CAUTIOUS / SKEPTICAL
- approvalConfidenceThreshold: AI仕訳候補を差し戻す確度閾値
- busySeasonWeakness
- reviewTendency
- clientRelationshipStyle

## 架空顧客ペルソナ

- clientId
- displayName（架空名）
- industry
- scaleBand
- fiscalYearEndMonth
- monthlyClosingDay
- hasBookkeeper
- documentDelayTendency: LOW / MEDIUM / HIGH
- journalQuirks
- personalExpenseMixingTendency: LOW / MEDIUM / HIGH
- questionFrequency: LOW / MEDIUM / HIGH
- responseSpeed: FAST / NORMAL / SLOW
- taxSavingInterest: LOW / MEDIUM / HIGH
- openIssues
- assignedTaxAccountantId

ペルソナは性格設定ではなく、月次チェック、資料依頼、承認、状態更新の
シミュレーション条件として使う。
