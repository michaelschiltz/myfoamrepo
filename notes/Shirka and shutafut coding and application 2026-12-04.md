---
title: Shirka and shutafut coding and application 2026-12-04
type: reference
tags: [entity-shielding, limited-liability, coding-ontology, provenance]
project: HistorEE
source-session: shirka-shutafut-coding-2026-12-04
database: [organizational_forms, loss_mitigation_forms]
created: 2026-12-04
status: seed
---

# Shirka and shutafut coding and application 2026-12-04

Three new rows were coded blind, each with an `_alloc` row: `shirka_mufawada` and `shirka_inan` (`OF-1083`–`OF-1148`), from al-Sarakhsī, *al-Mabsūṭ* 11, *Kitāb al-sharika*, pp. 150–219; and `shutafut` (`OF-1149`–`OF-1181`), from Maimonides, *Hilkhot sheluḥin ve-shutafin*, chs. 4–5 and 9–10. The `_alloc` rows are `LM-0842`–`LM-0871`. Both sources were read as e-texts, unchecked against print. Every cell is `primary-normative`, coded as the rule that holds absent a pact.

## What the matrix learned

- **Suretyship is the whole difference between *mufāwaḍa* and *ʿinān*.** *Mufāwaḍa* «contains suretyship and agency»: the creditor «may take whichever of them he wishes for the whole of it» (p. 182). `LR1` is `unlimited-joint` and `AP3` 0. *ʿInān* «contains agency without suretyship»: the contracting partner owes the whole debt and the other is not answerable (pp. 174, 201). `LR1` is `unlimited-several` and `AP3` P, a new owner-shielding signature. Every other cell agrees.
- **The law and the deeds are not one witness.** The census's Geniza rows are deeds drafted under rabbinic law; `shutafut` is that law as Maimonides codifies it. That is the norm-against-deed comparison of [[Doctrine, deed and conduct are three layers and the time-average test needs all three]], not a corroboration.
- **Loss by head.** Where all partners dealt, Maimonides divides gain and loss «by their number and not by the money» (4:3); the Ḥanafī forms divide loss by capital, and a contrary stipulation is void. No column carries the difference: all three code `RB1`/`RB2` = shared.
- **"Like one person" is not a legal person.** Al-Sarakhsī says three times that the two *mufāwiḍ*s are «like one person» in trade, while the partnership stands. MS ruled that this describes the partners' unity: `LP1` stays `.NR`.
- **A two-limb characteristic fails when either limb fails** (ruled for `AP2`). The `commenda` cell of `OF-R0091` is flagged for recode under the rule.
- **Not independent of `mudaraba_alloc`.** That row and the two *shirka* rows rest on one author and one work, so on the trustee's oath and the void liability stipulation they are one witness.

## Blind economy

- **The priors were committed after the sources were opened.** The import failed unnoticed (`python` is not on the machine, `python3` is), and the coder went on the report «Everything was pushed». Ordering rests on the coding chat's transcript only. The rule now: the coder confirms the priors commit by its hash ([[Blind re-coding workflow - operator, coder, application]]).
- **The operator hit 104 of 129 cells exactly; 11 of the 25 misses fell on alternatives it named.** The coder's own priors hit 106, with the caveat above.
- **Three leaks found by the coder in the bundle**, declared in its priors: a corrections file named in the pre-commit hook, two vocabulary additions dated the day before, and two unredacted MOC headings in [[MOC - Islamic contract doctrine]].
- Scoring is in HistorEE_codebooks logbook 4, 2026-12-04 (ii).

## Links

- [[Suretyship alone separates the mufawada from the inan partnership]]
- [[Maimonides divides partnership loss by head and al-Sarakhsi by capital]]
- [[Al-Sarakhsi's like one person is a unity of the partners not a legal person]]
- [[In solidum carries three senses that code differently]]
- [[Entity shielding and owner shielding protect different trajectories]]
- [[Castilian compania coding and application 2026-12-01]]
- [[MOC - Islamic contract doctrine]]
- [[MOC - Entity-shielding and corporate forms]]
- [[MOC - HistorEE]]
