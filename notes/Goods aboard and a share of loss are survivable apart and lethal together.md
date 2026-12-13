---
title: Goods aboard and a share of loss are survivable apart and lethal together
type: permanent
tags: [absorbing-barrier, time-average, risk-sharing, commenda, sea-loan, skin-in-the-game]
project: HistorEE
source-session: historee-models-same-ship-2026-12-13
created: 2026-12-13
status: seed
---

# Goods aboard and a share of loss are survivable apart and lethal together

A working partner in a comanda could be exposed to a wreck in two ways: through goods of his own carried on the comanda's ship, and through a share of the investor's loss. In HistorEE_models, at the Antwerp hazard (one voyage in 33 lost outright, nothing salvaged), **each exposure alone is survivable, and the two together are not.** The figures are for while the partnership lasts:

| His goods | His share of loss | Result |
|---|---|---|
| Half his savings on the comanda's ship | none | survival 1.000 |
| At home | profit share up to 0.19–0.25 | survivable |
| Half his savings on the comanda's ship | any share from 0.10 | no survivable share at any swing level tested (best 0.57–0.69) |

The same wreck takes his goods and charges him his share of the investor's loss. On a small profit share his savings rebuild too slowly to absorb a second such blow. On two thirds of the profit, under Maimonides' default, they rebuild fast enough to survive four centuries in five, against nine in ten at home.

## The record beside it

- **Goods on board** (Madurell docs. 203, 222). These sit in a Barcelona census that puts the peril on the investor in 199 of 202 comandas.
- **The *Consolat*'s model case has neither exposure.** Commendataries carry nothing of their own and owe nothing for a comanda lost without fault (caps. 209–211).

Both are combinations the model finds survivable. This is a reading beside the model, not a test. The test is a count: whether any act in the census that requires the agent's goods aboard also puts a share of the loss on him. It has to be pre-registered, and it must declare that the census also set MS's forecasts.

## The sea loan as a remedy

With a sea loan at the fair premium (about 3 % a year), the lender bears the wreck, and a share of loss stays survivable, up to 0.16–0.32. At three times the fair premium no share is survivable, because the premium drains savings that a small profit share cannot rebuild. Historical sea-loan premiums were far above the fair rate (25–33 % for western Mediterranean round trips, with interest; Harris 2023, page not read). So the remedy cost most where it was needed most. *Naviganti* then took it away in the Latin West ([[Naviganti - Latin Christendom rejected the sea loan too]]).

## His capital in the venture instead (sixth round)

The record has a third place for the agent's capital: committed to the joint venture beside the investor's (the Venetian *societas maris*; the Catalan *ad societatem*). In the model that placing escapes the double blow. At a tenth of the loss under the Catalan rule, his survival is 1.000 with half his savings in the venture, against 0.572 with half aboard. Two loss rules then part sharply:
- **Loss following contribution** (the Venetian "remainder shared as contributed") makes his capital safe at every profit share from 0.10 to 0.50.
- **Loss following the profit share, out of his estate** (the Catalan rule) stays as narrow as at home, up to 0.17–0.21.

The record has the first in number (32 of 121 Venetian instances are *societas maris*) and the second rarely (2 of 118 Madurell instances). That is a reading beside the model, not a test.

## Weak points

- **The riding share is assumed.** The sources do not give the share of an agent's wealth that travelled with a comanda.
- **After the partnership dissolves, the model's solo rule favours a poorer partner,** whose savings sit idle below `kmin`. That inflates survival with goods aboard against at home (0.947 against 0.909). The figures above avoid it by holding the partnership intact (investor replaced on ruin), which is a diagnostic, not a pre-registered result.
- **Why investors wanted the agent's goods aboard** (doc. 222) is an incentive question, the informational account. The model shows only that the clause cost a loss-free agent nothing while the partnership lasted ([[Skin in the game is asymmetric in the mudaraba]]).

## Links

- [[Outright loss narrows the share of loss a labour partner can survive at sea]]
- [[Carrying one's own goods pays over a working life and loses over a century]]
- [[A forecast from the record pitted against a forecast from the code locates where model and history part]]
- [[The sea loan is a contingent claim not a loan]]
- [[MOC - Risk-sharing vs risk-pricing]]
- [[MOC - HistorEE]]

## Source

HistorEE_models, unreleased: `scripts/same_ship.jl`, `reference/same_ship.csv`. The predictions were anchored before the run (`predictions/2026-12-13-same-ship.md`, commits e88bb9b and df618c5) and scored in `-SCORED.md`: six of seven hit; Brier from the code 0.174, from the record 0.202. The diagnostic is in the scoring file.
