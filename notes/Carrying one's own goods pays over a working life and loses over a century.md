---
title: Carrying one's own goods pays over a working life and loses over a century
type: permanent
tags: [time-average, ensemble-average, absorbing-barrier, survivorship-bias, commenda, skin-in-the-game]
project: HistorEE
source-session: historee-models-capital-in-venture-2026-12-13
created: 2026-12-13
status: seed
---

# Carrying one's own goods pays over a working life and loses over a century

A working partner who ships half his savings as goods of his own on the comanda's ship, while bearing a tenth of the investor's loss, faces a gamble whose verdict depends on the horizon. The figures come from HistorEE_models at the Antwerp hazard (one voyage in 33 lost outright, nothing salvaged) and swings of about 20 %:

| Horizon | His survival | Typical agent's growth | With goods kept at home |
|---|---|---|---|
| 25 years (a working life; assumed) | 86 % | 3.0 % a year | 1.9 % |
| 100 years | 57 % | 1.5 % a year | 2.2 % |

**Over a working life the gamble pays the typical agent, and most come through. Over a century it leaves the typical agent poorer and ruins two in five.** Over a short horizon most players of a long-run losing game are ahead. This is the time-average reversal of ergodicity economics at the scale of a career: the coin toss of Part 1, played by a factor rather than a gambler.

MS proposed it on 2026-12-13, before the run, as a "note in the margin". Taking on the risk of investing one's own capital may have been a gamble that some won by a few lucky voyages, though it ruins in the long run. Both forecasts then leaned against it (MS 0.30 and 0.40, ai 0.45), and the run bore it out.

## What it does to the record

The deeds we have of agents who carried their own goods come disproportionately from careers in which the gamble paid. The lucky ones became investors and left more paper. That is the selection described in [[Conditioning on survival is an ensemble operation]] and [[Persistence samples are conditioned on non-absorption]]. Reading such deeds as evidence that carrying goods was prudent reads the survivors' growth as the practice's, and the note forbids exactly that.

## Weak points

- **The 25-year horizon is an assumption.** The project's sources give no career lengths.
- **The model has no exit and no replacement.** The agent who stops carrying goods once he is ahead, which is the natural strategy against this reversal, is not modelled, and nor are new agents replacing the ruined.
- **The riding share (half) is assumed.**
- **This is a property of the model.** No claim follows about what agents intended ([[Time-average optimization is a survivorship property not an intention]]).

## Links

- [[Goods aboard and a share of loss are survivable apart and lethal together]]
- [[Outright loss narrows the share of loss a labour partner can survive at sea]]
- [[A forecast from the record pitted against a forecast from the code locates where model and history part]]
- [[MOC - Ergodicity and the time-ensemble distinction]]
- [[MOC - HistorEE]]

## Source

HistorEE_models, unreleased: `scripts/capital_in_venture.jl`, `reference/capital_in_venture.csv`. The predictions were anchored before the run (`predictions/2026-12-13-capital-in-venture.md`, commit dc16a9f) and scored in `-SCORED.md` (Q4 and Q5).
