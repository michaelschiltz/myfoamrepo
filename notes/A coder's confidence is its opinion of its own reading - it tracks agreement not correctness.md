---
title: A coder's confidence is its opinion of its own reading - it tracks agreement not correctness
type: permanent
tags: [verification, coding-ontology, provenance]
project: HistorEE
source-session: lighthouse-failure-modes-2026-12-18
database: [organizational_forms, loss_mitigation_forms]
created: 2026-12-18
status: seed
---

# A coder's confidence is its opinion of its own reading — it tracks agreement, not correctness

**Every `confidence` value in the two datasets was set by the model that coded the cell, and the codebook defines it only as "Confidence in the coding. Orthogonal to value."** It is HistorEE's form of the eleventh failure mode on Project Lighthouse's checklist: there the 0–10 surprise score is a model opinion, and votes set review priority but never a label (see [[Model-read mathematical manuscripts - Godel had a proof checker, Lighthouse a false-positive protocol]]). Here 1,360 cells carry `high`, `medium` or `low` (783 in `organizational_forms`, 577 in `loss_mitigation_forms`), all `coder = ai`.

## What it tracks

Against the blind recodings in both `recodings.csv` files (condition `blind`), the original cell's confidence sorts agreement:

| Original confidence | Recoded | Disagree     |
|---------------------|---------|--------------|
| high                | 81      | 4 (5%)       |
| medium              | 83      | 34 (41%)     |
| low                 | 6       | 4            |

The recoder's own confidence sorts it too: none of 48 `high` recodings disagreed, 9 of 63 `medium`, 16 of 33 `low`.

**The label is informative, but about the wrong thing.** The agreement is between two models reading the same text, and [[Two blind model transcribers agree where both are wrong - agreement is not a reference]] shows what such agreement misses: the readings both models regularise the same way. Confidence predicts whether a second model will concur, not whether the page supports the value.

⚠️ A rough cut: passes, models, prompts and source classes pooled; at least one row marked `blind` records a leak (`LM-R0001`, README leak 1); no test of significance.

## The rule

- **`confidence` never weights, filters or ranks cells in an analysis.** No script uses it now (only `check_vocabularies.py` validates it), and the rule keeps it so. A confidence-weighted result would carry the coder's self-assessment into the finding.
- **It may order the review queue**, as Lighthouse's votes do: low and medium cells first.
- **It becomes evidence only when calibrated against the page.** Cells reviewed `source-checked` are the reference: the share of each confidence level changed at review is the calibration, and it has not been measured.

## For the panel

The coder's confidence is recorded so that it can be tested, not trusted. It sets the order of review, never the result. Its relation to agreement between coders is measured; its relation to correctness against the source is the next measurement.

## Links

- [[Model-read mathematical manuscripts - Godel had a proof checker, Lighthouse a false-positive protocol]]
- [[A coder's claim to have read a source in full is a self-report until a page count backs it]]
- [[Two blind model transcribers agree where both are wrong - agreement is not a reference]]
- [[A blind is a property of the channel not of the dataset]]
- [[MOC - Historiography and method]]
- [[MOC - ERC Synergy Grant]]
- [[MOC - HistorEE]]

## Source

`HistorEE_codebooks` at commit `4ba78b0`: `datasets/*/data.csv` (counts of `confidence` and `coder`), `datasets/*/recodings.csv` (rows with `condition = blind`, joined to `data.csv` on `record_id`), `datasets/loss_mitigation_forms/codebook.md` (definition of `confidence`), `scripts/` (searched for uses of `confidence`). Counted on 2026-12-18. Lighthouse failure mode 11 from `docs/FALSE_POSITIVES.md` at commit `c65be885`, as summarised in the Gödel/Lighthouse note.
