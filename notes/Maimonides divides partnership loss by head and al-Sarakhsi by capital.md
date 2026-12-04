---
title: Maimonides divides partnership loss by head and al-Sarakhsi by capital
type: permanent
tags: [comparative, coding-ontology]
project: HistorEE
source-session: shirka-shutafut-coding-2026-12-04
database: [organizational_forms, loss_mitigation_forms]
created: 2026-12-04
status: seed
---

# Maimonides divides partnership loss by head and al-Sarakhsi by capital

**Where every partner has dealt with the common purse, Maimonides divides gain and loss «equally, by their number and not by the money» (*Sheluḥin ve-shutafin* 4:3). Al-Sarakhsī divides loss by capital, and holds void any pact that divides it otherwise.** The two codifications part on the default and on what a contrary pact can do.

## The rules

- **Maimonides.** Three partners put a *maneh*, two hundred and three hundred into the purse, all three deal with it, and it gains or loses: the gain or the loss is shared «בְּשָׁוֶה לְפִי מִנְיָנָם וְלֹא לְפִי הַמָּעוֹת» (4:3). Division follows the money only where the coins still lay unspent and changed in value because the king or the townsmen altered the coinage (4:3). A pact departing from the default stands: «they divide as they stipulated, for every stipulation in money matters stands» (4:3).
- **Al-Sarakhsī.** In the *ʿinān* «profit is as they stipulated, and loss falls on the capital», and «there is no disagreement that a stipulation of loss otherwise than by the amount of capital is void» (p. 156). The ground given is that «loss is the perishing of part of the capital» (pp. 157, 165). The *mufāwaḍa* requires equal capitals (p. 153), so by head and by capital coincide there and the contrast bites against the *ʿinān*.

## What it does in the matrix

**Nothing, and that is the finding.** All three rows code `RB1`/`RB2` = `shared`. The value set names who bears a loss, by role or by breadth, and not the key on which it is apportioned, so the operative difference sits in the cells' notes. Where every partner both contributes and works, `capital-provider`, `shared` and `all-stakeholders` are all true at once, which is a further sign that the pair is asking the wrong question of these forms.

It is not proposed as a characteristic. Repairing the vocabulary in the batch that found the gap would be retrospective selection, and whether an apportioning key ever takes a value the existing cells do not predict is a question only more forms can answer.

## Why it matters for the argument

**Interpretation, ours.** The two keys load a drawdown on different trajectories. Take Maimonides' own purse of 100, 200 and 300, and let it lose 300:

| Partner | Contributed | Loss by head    | Loss by capital |
| ------- | ----------- | --------------- | --------------- |
| A       | 100         | 100 (all of it) | 50              |
| B       | 200         | 100             | 100             |
| C       | 300         | 100             | 150             |

By head, the smallest contributor is wiped out while the largest keeps two-thirds of his stake. The rule is equal in shares and unequal in proportional loss, and so it exposes the partner with the least in the venture to ruin first. The Ḥanafī key keeps every partner's proportional loss equal and forbids the partners to contract out of it. Which key the Geniza deeds actually used, drafted as they were under rabbinic law, is a deed-layer question that the codification cannot settle ([[Doctrine, deed and conduct are three layers and the time-average test needs all three]], [[Geniza partnership documents - where the census's isqa and qirad evidence sits]]).

## Where this is soft

- **One codifier against one jurist.** Neither text has been checked against print: the Maimonides is the unvocalised Torat Emet e-text and the al-Sarakhsī the Shāmila e-text [verify].
- **The by-head rule is conditioned on all partners having dealt.** Where one partner works and the others do not, 4:3 does not state the rule, and this note claims nothing about it.
- **The illustration is arithmetic, not a source.** No text gives a ruinous case.

## Links

- [[The commenda and the qirad do not separate on loss allocation]]
- [[The isqa refuses the agent's shield]]
- [[The Hanafi investor answers beyond his capital for the agent's purchases and the Maliki does not]]
- [[Suretyship alone separates the mufawada from the inan partnership]]
- [[Shirka and shutafut coding and application 2026-12-04]]
- [[MOC - Islamic contract doctrine]]
- [[MOC - Geniza archives]]
- [[MOC - HistorEE]]

## Source

Maimonides, *Mishneh Torah*, *Hilkhot sheluḥin ve-shutafin* 4:3 (Torat Emet e-text via Sefaria); al-Sarakhsī, *al-Mabsūṭ* 11, pp. 153, 156–158, 165 (Shāmila book 5423); translations the coder's. HistorEE_codebooks pass `shirka-shutafut-coding-2026-12-04`: the `RB1`/`RB2` notes of `shutafut_alloc`, `shirka_inan_alloc` and `shirka_mufawada_alloc` (`LM-0842`–`LM-0871`), and `records/NOTES-shirka-shutafut-coding-2026-12-04.md`.
