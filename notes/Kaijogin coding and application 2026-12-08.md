---
title: Kaijogin coding and application 2026-12-08
type: reference
tags: [sea-loan, bottomry, risk-pricing, coding-ontology, provenance]
project: HistorEE
source-session: kaijogin-coding-2026-12-08
database: [loss_mitigation_forms]
created: 2026-12-08
status: seed
---

# Kaijogin coding and application 2026-12-08

`kaijogin` (海上銀; *nagegane* 投銀 in the literature) was coded blind from 65 instances: Matsutake 1989a and 1989b, read on the page images; eight Fukuoka City Museum images of the Shimai papers; and the Portuguese bond printed by Oka 2001. The form has 16 loans, dated 1614–1640, in Japanese, Chinese and Portuguese. Eleven rows were entered, `LM-0872`–`LM-0882`; `LS3` went in last, after a ruling was reopened. Every cell is `primary-transactional`.

## What the matrix learned

- **The deeds say who carries the sea, in their own words.** 「海上之儀は不存候」, 'the matter of the sea I do not know', is the borrower disclaiming the peril, so the lender bears it (eight deeds). The Chinese 「風水不虞，聴天之命」 and the Portuguese «o Risco no navio …» do the same work. A rescheduled Portuguese debt of 1633 has to say the opposite in words, «não correrá risco». `RB1` is capital-provider and `RB4` 1, articulated.
- **The borrower carries everything but the sea, also in words.** 「さきさきにていか様之儀にて御候共，右之舟帰朝仕候はば，無相違反弁可申候」 (four deeds). `RB2` is labour-provider, articulated. The label does not fit a debtor trading with borrowed silver, and MS kept it.
- **It is the sea loan in Japanese dress, on this census's terms.** It agrees with `sea_loan` on six of the nine characteristics both code. It differs on `PR1`, 1 for P, because the premiums are fixed per voyage in every deed; on `RB3`; and on `LS3`, `.NR` for 1, because no deed binds the borrower's person or estate. Against `respondentia` only the object of security differs.
- **The first `surety` in the census.** Two Chinese deeds name a guarantor (請人). The Japanese deeds name none, and the silence is not coded `none`.
- **No column for three devices that diversify the lender:** the advance split across ships with pro-rata discharge, several lenders in one bond, and a fixed surcharge for a wintering abroad (かこい). They are in the notes. See [[Pricing is orthogonal to mitigation mechanism not a stage of it]].
- **The premium may be a price of credit.** Eleven Chinese loans timed to the ship's arrival carry no sea clause and rates as high (35–80%). `PR1` 1 is analyst-imposed, and the counter-evidence is in the cell.

## Blind economy

- **Ordering held.** The priors were committed (`4bf51f7`) and confirmed by hash before any source was opened; the coding record followed at `98e6a22`. Both are in the research ledger.
- **Scores.** The operator scored 10 of 11 cells; its row-level prediction failed at 6 matches against 7. The coder's priors matched 11 of 11 values, cheaply: C1 discloses the two defining cells.
- **A redaction removed a rule.** The operator added `LS3` because recourse beyond the pledge is what [[Bottomry separates from the sea loan on recourse not on collateral]]. The bundle's `LS3` definition had 'the sea-loan family, where it is exact' redacted. The coder then challenged the cell on the commenda locator ground, and MS withdrew it. Told of the redacted clause, he reopened the ruling, and the frozen `.NR` went in (`LM-0882`): no deed binds the borrower's person or estate, and none confines him to a pledge. Compare [[A blind re-coding is only blind if the value sets are]]: here the definitions were not.
- Scoring is in HistorEE_codebooks logbook 4, 2026-12-08. The rulings are in `records/RULINGS-kaijogin-adjudication-2026-12-08.md` and `records/RULINGS-kaijogin-ruling-2-reopened-2026-12-08.md`.

## Links

- [[The sea loan is a contingent claim not a loan]]
- [[Estado da India sweep and sea-loan sources 2026-12-06]]
- [[Blind re-coding workflow - operator, coder, application]]
- [[MOC - Risk-sharing vs risk-pricing]]
- [[MOC - Japanese archives]]
- [[MOC - HistorEE]]
