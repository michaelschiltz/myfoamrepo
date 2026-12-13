---
title: Lumpy loss alone closes the labour partner's share of loss at sea
type: permanent
tags: [absorbing-barrier, time-average, risk-sharing, commenda, isqa, marine-insurance]
project: HistorEE
source-session: historee-models-calibrated-jumps-2026-12-13
created: 2026-12-13
status: seed
---

# Lumpy loss alone closes the labour partner's share of loss at sea

## Withdrawn 2026-12-13, pending the rerun

**The claim in the title is withdrawn.** The closing is produced by how the model invests the labour partner's savings, not by the loss rule. In `settle(::Contract)` his wealth outside the partnership runs with `alone`. Once it reaches `kmin` = 0.5, it is a single venture of his own each year, exposed to the same outright loss, and with nothing salvaged one loss ruins him.

Under the *Consolat* rule he bears no loss at all, so that venture is his only route to ruin, and his survival still falls with the hazard. At σ = 0.20, two ventures, a tenth of the profit, it is:

| Hazard | *Consolat* rule | Loss as profit share |
|---|---|---|
| 0 | 1.00 | 0.99 |
| 0.005 | 0.85 | 0.82 |
| 0.03 | 0.45 | 0.42 |
| 0.05 | 0.37 | 0.36 |

With half salvaged it is 1.00 at every hazard. No contract tested keeps him alive at sea, the *Consolat* comanda included. The sentence below that "only the zero-agent-loss contracts keep him alive" is withdrawn with the title.

**What survives is narrower.** Above a tenth of the profit, a loss share still costs him survival beyond that ceiling. At a quarter share and a hazard of 0.03, his survival is 0.19 against 0.38 without a loss share. The Roman default gives 0.12 against 0.33 at the same profit share.

The investor's break-even shares are affected too. When the partner is ruined the partnership dissolves, and the investor's capital sits idle, so the diversification figures below are also withdrawn pending the rerun. The single-venture result is not: there the investor's own capital is lost outright.

The rerun holds his savings idle during the partnership. It is the fourth pre-registered round of HistorEE_models, and its readings replace this note's. The errata are in `predictions/2026-12-13-calibrated-jumps-SCORED.md` and `-recalibrated-hazard-SCORED.md`.

**Replaced by [[Outright loss narrows the share of loss a labour partner can survive at sea]]** (the rerun with his savings held at home or spread by capital).

The original text follows unchanged.

In the commenda setting of HistorEE_models (investor 1, labour partner 0.2 and unable to trade alone, ruin absorbing at a tenth of each start, a century of annual ventures), adding the outright loss of a venture at a hazard of 0.05–0.20 a year, with no salvage, makes every contract in which the labour partner bears loss in proportion to his profit share non-survivable for him. This holds at every diffusion tested (σ 0.10–0.30). The comparison is held at **equal ensemble mean**: the drift is raised so that a venture's expected return is the same with jumps as without. The jump changes only the shape of the risk, and every effect it has is a gap between the time average and the ensemble average.

On land (no jumps, σ = 0.15) the same contracts are survivable across profit shares of 0.10–0.50. The terrain pattern — agent-borne loss tolerated on land, shed at sea — therefore does not need the sea to be more volatile, only lumpier. The 2026-12-12 run had needed σ above 0.2–0.3 to produce it.

## What else the run showed

- **The defaults that put loss on the worker are lethal to him at sea.** At σ = 0.20, two ventures, λ = 0.10, B's survival is:
  - 0.086 under the Maimonidean half-loan default (two thirds of profit, a third of loss, Sheluḥin 6:3);
  - 0.002 under the Roman equal default.

  Only the zero-agent-loss contracts keep him alive: the *Consolat* comanda, the muḍāraba, Hevia's default, and the Servian permission at its limit.
- **Diversification is a condition of the contract, not an option of the investor.** With all capital in one venture a year, no profit share lets the investor break even at any positive hazard. With four ventures, his break-even share at λ = 0.10 is 0.66–0.76.
- **Netting over a four-year term does not save the worker from total loss** (+0.01 at λ = 0.10). It helps only where losses are moderate.

## Weak points

- **The hazard is an upper bound.** It was calibrated from premiums, and claims evidence puts total losses at about a third of the premium ([[Premiums overstate the total-loss hazard about threefold]]). The result already holds at λ = 0.05.
- **Equal mean is a modelling choice.** It isolates the shape of the risk; it does not say that sea and land trade earned the same.
- **Losses are independent across ventures.** A storm or a war season is correlated loss ([[Pooling's sign is set by the correlation of its baskets]]).
- **This is a property of the model, not a reading of the record.** That a permitted rule survives better under these assumptions does not show that jurists chose it for that reason. Reading the rule's rationale off its survival is the backward inference that `survivorship-bias` names. The rival account is informational: Williamson found less commercial risk-sharing in the more hazardous Venetian ventures ([[No prior work runs historical loss rules through simulated survival]]).

## Links

- [[Pooling pays only where ventures grow on average]]
- [[The isqa refuses the agent's shield]]
- [[Isqa qirad and commenda are a liability-variable triad]]
- [[An absorbing barrier breaks ergodicity by construction]]
- [[MOC - Risk-sharing vs risk-pricing]]
- [[MOC - Ergodicity and the time-ensemble distinction]]
- [[MOC - HistorEE]]

## Source

HistorEE_models 0.2.0 (doi:10.5281/zenodo.25130479): `scripts/calibrated_regions.jl`, `reference/calibrated_regions.csv`. The predictions were anchored before the run (`predictions/2026-12-13-calibrated-jumps.md`, commit 0a7142e) and scored in `-SCORED.md`: eight of nine items hit, and Q6 (netting) missed.
