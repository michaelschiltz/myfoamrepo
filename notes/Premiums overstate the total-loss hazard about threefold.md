---
title: Premiums overstate the total-loss hazard about threefold
type: permanent
tags: [marine-insurance, risk-pricing, absorbing-barrier]
project: HistorEE
source-session: historee-models-calibrated-jumps-2026-12-13
created: 2026-12-13
status: seed
---

# Premiums overstate the total-loss hazard about threefold

A premium is not a probability of total loss. Henriquez's Antwerp broker ledgers of 1562–63 are the one source in hand that records claims beside premiums. They give:

- **Premiums:** a mean of 7.70 % of insured value (n = 1,471);
- **Total losses:** 2.6 % of policies (33 of 1,259 written before the cutoff that leaves time for claims to be entered);
- **Partial damage:** 9.3 % of policies, at a mean of 7.26 % of insured value;
- **Claims paid:** about 58 % of premiums collected, the ratio of table 8's means.

The premium is priced on outright loss, on damage and on a margin. The outright-loss share is about a third of it.

Two other sources agree in direction:

- Iodice calls Genoese underwriting of the 1560s a zero-sum game, which means the margin was small.
- Bracci's Florentine ledgers show outgoings of 0.91 and 1.66 times income in two runs of years, so claims could exceed premiums in bad years.

## Consequence

Reading Heers' 1485 hull rates (8–12 % a year for large ships) as total-loss probabilities, as the first calibration of HistorEE_models did, gives a hazard of about 0.10 a year. That figure is an upper bound. A central value of 0.03–0.05 is better supported. The finding in [[Lumpy loss alone closes the labour partner's share of loss at sea]] holds at 0.05. (That finding was withdrawn on 2026-12-13: the closing comes from how the model invests the partner's savings; see that note.)

## Weak points

- **Policies are not ships.** Several policies can cover one voyage, so 2.6 % of policies is not 2.6 % of voyages.
- **The record is short.** One broker, fourteen months, and a single route (Mazarrón–Antwerp, alum) with losses on 7 of 25 voyages. The authors say themselves that losses were few.
- **The hull–cargo mapping is open.** Antwerp cargo policies and Genoese hull time policies are different objects, and the ratio is carried from one to the other.

## Links

- [[A concealed premium is evidence about the notary not about the price]]
- [[Insurance is a split-off from the sea loan not a coordinate mechanism]]
- [[MOC - Risk-sharing vs risk-pricing]]
- [[MOC - HistorEE]]

## Source

Puttevils and Deloof 2017, *JEH* 77: p. 811 (mean premium), p. 820 and n. 38 (claims, cutoff), p. 826 table 8 (underwriter portfolios). Zotero `5JDWP8PX`. HistorEE_models `calibration/premium_sources.csv`, rows `putt-*`.
