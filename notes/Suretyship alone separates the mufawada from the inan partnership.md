---
title: Suretyship alone separates the mufawada from the inan partnership
type: permanent
tags: [entity-shielding, asset-partitioning, limited-liability, principal-agent]
project: HistorEE
source-session: shirka-shutafut-coding-2026-12-04
database: [organizational_forms]
created: 2026-12-04
status: seed
---

# Suretyship alone separates the mufawada from the inan partnership

**Al-Sarakhsī builds both Ḥanafī partnerships on mutual agency (*wakāla*) and gives mutual suretyship (*kafāla*) to the *mufāwaḍa* alone. Every difference in the partners' exposure to creditors follows from that one term.** In the *ʿinān* the partner who contracted answers for the whole debt and his partner does not answer at all. In the *mufāwaḍa* the creditor takes either partner for the whole.

## The rules

- **Mufāwaḍa.** «By the rule of suretyship each of them is made answerable for what is owed by the other on account of trade» (p. 177). The creditor «may take whichever of them he wishes for the whole of it, because [each] is principal for half and surety for his partner for half» (p. 182). Each is surety for the other «for what is owed on account of a cause that admits partnership» (p. 205). The suretyship stops at trade: a *mufāwiḍ* is not bound by his partner's dower or compensation for injury (p. 189).
- **ʿInān.** It «contains agency without suretyship, and by the rule of agency neither of them can be called on for what the other owes» (p. 174). «The whole debt binds the one who acknowledges it, if he was the one who contracted it», because «the rights and duties of a contract attach to the one who concluded it» (p. 174). In *ʿinān* «no one but the hirer is held for it … his partner is not surety for him» (p. 201), and a partner's usurpation is not charged to the other (p. 204).
- **The mandate is the boundary.** «Neither partner consented to the other's dealings except to the amount they made the capital» (p. 174). «The power to incur debt is not conferred by *ʿinān*, and is conferred by *mufāwaḍa*» (p. 211).

## What it does in the matrix

`AP3` and `LR1` are the only cells on which the two rows take different values, and both follow from *kafāla*:

| Cell  | `shirka_mufawada`       | `shirka_inan`               |
| ----- | ----------------------- | --------------------------- |
| `AP3` | 0, high                 | P, medium                   |
| `LR1` | `unlimited-joint`, high | `unlimited-several`, medium |

`AP3` = P on `shirka_inan` is a new owner-shielding signature in the census: the estate of the partner who did not contract is out of the creditor's reach, and the estate of the partner who did is not.

## Why it matters for the argument

**The owner shielding is produced by withholding a term, not by a grant.** The *ʿinān* partner is protected because nobody made him a surety, and his exposure ends where his partner's mandate ends, at the capital. That is attribution: it decides who is a debtor, as the Genoese name rule does ([[The name rule sorts debtors and is not an early form of limited liability]]). It is also the same boundary that partitions the Ḥanafī investor's estate in the *muḍāraba*, where the mandate and not the capital marks the edge ([[The Hanafi investor answers beyond his capital for the agent's purchases and the Maliki does not]]). One jurist, using one doctrinal apparatus, produces both regimes by adding or omitting a single contract inside the partnership.

## Where this is soft

- **One author, one work, one e-text.** The pages come from the Shāmila text following the printed pagination and are unchecked against the page images [verify].
- **`AP3` = P on *ʿinān* depends on the locator.** With `CF1` = 0 the characteristic falls back to the members (coding notes, §4). A different locator could move it.
- **The two cells are one degree of freedom.** Both follow from the presence or absence of *kafāla*, and both sit in the `agent-loss-exposure` group. Counting them as two separations would double-count one fact.
- **This describes the coded rows and makes no similarity claim.** That the rows differ only here does not make the forms near each other: no weighting is declared for it.
- **Normative, absent a pact.** What merchants drafted is a separate question ([[Doctrine, deed and conduct are three layers and the time-average test needs all three]]).

## Links

- [[Entity shielding and owner shielding protect different trajectories]]
- [[In solidum carries three senses that code differently]]
- [[Naming a partner pledges his wealth trajectory to the company's credit]]
- [[Al-Sarakhsi's like one person is a unity of the partners not a legal person]]
- [[Shirka and shutafut coding and application 2026-12-04]]
- [[MOC - Islamic contract doctrine]]
- [[MOC - Entity-shielding and corporate forms]]
- [[MOC - HistorEE]]

## Source

Al-Sarakhsī, *al-Mabsūṭ* 11, *Kitāb al-sharika*, pp. 150–219 (Cairo, Maṭbaʿat al-Saʿāda; Shāmila book 5423), translations the coder's. HistorEE_codebooks pass `shirka-shutafut-coding-2026-12-04`: the `AP3` and `LR1` cells of `shirka_mufawada` and `shirka_inan` (`OF-1083`–`OF-1148`), and `records/INSTANCE-CHARS-shirka-shutafut-2026-12-04.csv` for the quoted passages.
