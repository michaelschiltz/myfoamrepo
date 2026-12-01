---
title: In solidum carries three senses that code differently
type: permanent
tags: [limited-liability, coding-ontology, comparative-concept]
project: HistorEE
source-session: compania-castilla-operator-2026-12-01
created: 2026-12-01
status: seed
---

# In solidum carries three senses that code differently

In the learned law of partnership, *in solidum* ("for the whole") is set against three different alternatives. A passage that says a partner is or is not liable *in solidum* can mean any of the three, and each bears on a different question.

1. **The whole debt against a share of it.** The alternative is *pro virili* or *pro rata*: each co-debtor answers for his fraction. This is the joint-and-several question. Morquecho, *De diuisione bonorum* (1607), lib. II, c. IV: a partner binds his partner only *pro virili* (body n. 19), unless several trade through one manager, «quia tunc omnes in solidum obligantur» (n. 20). Among partners «quilibet regulariter non habet contra alium actionem in solidum»; to outside creditors they are bound by merchant custom (n. 26).
2. **Beyond the stake against up to the stake.** The alternative is liability capped at what the partner put in. This is the limited-liability question. Morquecho n. 25: the partner who did not manage «non tenetur personaliter in solidum, nisi pro pecuniis, quas ipse in societate posuit». Hevia Bolaños, *Curia Philipica* II (1629), §30, gives the same rule.
3. **The full amount against what he can pay.** The alternative is condemnation *in id quod facere potest*, which leaves the debtor enough to live on. This is the *beneficium competentiae*. It caps nothing at the stake: the balance stays owed, to be paid if he recovers. Partidas 5.10.15 gives it to a partner sued by his co-partner over a debt «por razon de la compañia». Hevia, *Curia Filipica* I (1627), §17, n. 25, applies it to bar imprisonment: the partner «no puede ser conuenido sobre ello in solidum, sino solo en lo que puede hazer».

**For coding.** `LR1` takes the values `unlimited-joint`, `unlimited-several`, `limited` and `none`, for liability to third parties. Sense 1 decides between `unlimited-joint` and `unlimited-several`, and sense 2 between `limited` and the unlimited values, but in both cases only where the obligation runs to outside creditors. Where it runs between partners it is `CF2`'s question under the `LR1` locator rule. Sense 3 is never `LR1` evidence. It protects the debtor's person and subsistence, a protection that whole classes of Castilian debtors (nobles, doctors, minors, wives) also enjoyed, and it says nothing about what creditors could reach. Partidas 5.10.15 and Morquecho n. 26 both run partner against partner, so a passage can share a locator with sense 1 and still not be `LR1` evidence. The `compania_castilla` coder kept this apart without a rule: the *beneficium* of Hevia 1629 §50 went to `CF2` (OF-1015), not `LR1`.

The *commenda* and *comanda* sources use the same vocabulary. The same check applies to them.

## Links

- [[Morquecho 1607 on partners' liability to creditors]]
- [[Hevia's Curia Filipica bars a partner's imprisonment for a debt to his co-partners]]
- [[Castilian compania coding and application 2026-12-01]]
- [[MOC - Historiography and method]]
- [[MOC - Entity-shielding and corporate forms]]
- [[MOC - HistorEE]]
