---
title: Outright loss narrows the share of loss a labour partner can survive at sea
type: permanent
tags: [absorbing-barrier, time-average, risk-sharing, commenda, isqa, diversification]
project: HistorEE
source-session: historee-models-savings-settings-2026-12-13
created: 2026-12-13
status: seed
---

# Outright loss narrows the share of loss a labour partner can survive at sea

In the commenda setting of HistorEE_models, the investor holds 1 and the labour partner 0.2, and ruin is absorbing at a tenth of each start, over a century of annual ventures. The partner's own savings are kept out of harm's way while the partnership lasts. Under those conditions, the outright loss of a venture does not make a share of loss non-survivable for him. **It narrows the share he can survive.** The comparison is held at equal ensemble mean, with nothing salvaged, the investor's capital over two ventures, and the partner taking the same share of loss as of profit. The largest survivable share is:

| | σ = 0.10 | σ = 0.15 | σ = 0.20 |
|---|---|---|---|
| Land (no outright loss) | 0.50 | 0.50 | 0.45 |
| One voyage in 100 lost a year | 0.50 | 0.39 | 0.29 |
| One in 33 (the Antwerp hazard) | 0.25 | 0.22 | 0.19 |
| One in 20 | 0.18 | 0.17 | 0.16 |

With half the cargo salvaged, the largest survivable share at the Antwerp hazard is 0.50, 0.50 and 0.35. The terrain pattern, a working partner's share of loss tolerated on land and shed or cut down at sea, therefore follows from the lumpiness of sea loss as a matter of degree.

## What replaced what

This note replaces [[Lumpy loss alone closes the labour partner's share of loss at sea]], withdrawn the same day. That result was produced by the model putting all of the partner's savings on one ship of his own each year.

In the model, if he could spread his savings over ships as his capital allows, he would win back 87 % of the survival that keeping them at home wins back. **That is a counterfactual without a historical counterpart**, corrected the same day. In the record:
- the working partner's own goods travel with the comanda, on the same ship and in the same goods (Madurell docs. 203, 222);
- spreading over ships appears for men with capital (Cisa, docs. 132, 133, 139; doc. 204);
- the alternatives open to the working partner were to carry nothing (*Consolat* cap. 211), to commit his goods to the joint venture, or to shift the peril by sea loan or, later, insurance.

Access to diversification is set by capital. That asymmetry is what an ergodicity reading expects, and it makes the partnership's pool the one diversified position open to a man without capital. The reading is still to be tested.

## What else the run showed

- **The defaults keep their order.** At the Antwerp hazard and σ = 0.20, the partner's survival is 0.89 under Maimonides' default (two thirds of profit, a third of loss) and 0.63 under the Roman equal default. Servius' displacement of the equal default fits the ordering. That is a reading beside the model, not a test of it.
- **His fate is tied to the investor's.** Under the *Consolat* rule he bears no loss, yet survives only 91 centuries in 100 when the investor takes three quarters. The investor bears every loss and is ruined in 22 % of centuries, and his ruin dissolves the partnership.
- **Netting adds little once his savings are safe** (+0.00 to +0.04). Here the model and the record part. Rules that strike gain against loss before division are widespread (D. 17.2.30; Vic 1273; Geniza deed 3168). Either the model lacks what they protect against, such as correlated losses, or they answered something other than ruin.

## Weak points

- **The hazard** transfers a sixteenth-century Antwerp frequency to the fourteenth-century Mediterranean, at one voyage a year.
- **Recovery and land volatility are assumed.**
- **Losses are independent.** The record often puts the agent's own goods on the same ship as the comanda (Madurell docs. 203, 222), which is correlated exposure the model does not have.
- **This is a property of the model, not a reading of the record.** That a share survives better under these assumptions does not show that drafters chose it for that reason ([[Time-average optimization is a survivorship property not an intention]]).

## Links

- [[A forecast from the record pitted against a forecast from the code locates where model and history part]]
- [[Goods aboard and a share of loss are survivable apart and lethal together]]
- [[Lumpy loss alone closes the labour partner's share of loss at sea]]
- [[Premiums overstate the total-loss hazard about threefold]]
- [[No prior work runs historical loss rules through simulated survival]]
- [[The isqa refuses the agent's shield]]
- [[MOC - Risk-sharing vs risk-pricing]]
- [[MOC - Ergodicity and the time-ensemble distinction]]
- [[MOC - HistorEE]]

## Source

HistorEE_models, unreleased: `scripts/savings_settings.jl`, `reference/savings_settings.csv`. Predictions were anchored before the run (`predictions/2026-12-13-savings-settings.md`, commit 56813d9) and scored in `-SCORED.md`: four of seven hit; Brier from the code 0.236, from the record 0.273.
