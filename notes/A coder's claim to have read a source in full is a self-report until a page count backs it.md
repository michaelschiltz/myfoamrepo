---
title: A coder's claim to have read a source in full is a self-report until a page count backs it
type: permanent
tags: [verification, provenance, coding-ontology]
project: HistorEE
source-session: lighthouse-failure-modes-2026-12-18
database: [organizational_forms, loss_mitigation_forms]
created: 2026-12-18
status: seed
---

# A coder's claim to have read a source in full is a self-report until a page count backs it

**`source_read = full` is entered by the model that coded the cell, about its own reading, and nothing in the deposit checks it.** It is HistorEE's form of the tenth failure mode on Project Lighthouse's checklist, "fully read" when pages were skipped (see [[Model-read mathematical manuscripts - Godel had a proof checker, Lighthouse a false-positive protocol]]). Every cell in both datasets is `coder = ai`; 469 of them say `full` (395 in `organizational_forms`, 74 in `loss_mitigation_forms`), 872 `partial`, 516 `unknown`. The codebook calls the field "process metadata, not a claim about the source". A coded absence reads it as one all the same, because an absence is only as good as the reading that failed to find the clause ([[The OCR text layer evidences a clause's presence, not its absence]]).

## Where pages go missing without a sign

- **Tools truncate, and not all of them say so.** Zotero's full-text call stops at ten pages and prints `TRUNCATED`: on 2026-12-18 it returned 10 of the 55 pages of Williamson 2019. The Google Drive connector returns the first 80 pages of a PDF in a form that can look complete. A web fetch returns part of a page and says so only in a note.
- **Batch runs report success over dropped pages.** `scripts/audit_text_layer.py` exists because an OCR run can skip a page, or write it empty, without an error line.
- **Extraction loses material by position, not by content.** The date census of 2026-12-18 (ER-0026) found that not one of the 19 instances from docs. 1–45 of the Madurell edition had its date right: 15 coded `.NR`, four cut before the year. A block at the head of the volume failed together, and a check that samples clauses rather than counting units would have seen four errors in ten and no pattern ([[Comanda record eyeball check against the print 2026-11-20]]).

## The rule

- **A claim to have read names its pages.** "Read in full" means the page range of the source, checked against what the tool reports it returned. A coded absence rests on that range and no wider.
- **`full` is entered only where the pages are recorded**, in the cell's `notes` or the batch record. Otherwise the field says `partial` or `unknown`.
- **Coverage and correctness are separate checks.** The page count establishes presence. Whether the words on a page are the right words needs the image, as the Yamamoto double transcription showed ([[Two blind model transcribers agree where both are wrong - agreement is not a reference]]).
- The review rule already demands the strong form for absences: a reviewer marking a coded absence `source-checked` reads the whole of each instance it rests on (`CONTRIBUTING.md`, ruling of 2026-11-20).

## For the panel

Asked how the project knows its model coder read what it says it read: the coder's word is kept as process metadata and never cited as evidence. Coverage is established by page counts against the source's range, by censuses that read every unit of a field (ER-0026), and by a review rule that requires the whole instance to be read before an absence is confirmed.

⚠️ There is no measurement yet of how often `source_read = full` is wrong. Re-reading a seeded sample of `full` cells against their page ranges would give one. The error-rate register has no stage for it (`text-layer`, `ocr-rerun`, `transcription`, `translation`, `field-extraction`), so the row would need a new stage, `coverage`.

## Links

- [[Model-read mathematical manuscripts - Godel had a proof checker, Lighthouse a false-positive protocol]]
- [[A coder's confidence is its opinion of its own reading - it tracks agreement not correctness]]
- [[The OCR text layer evidences a clause's presence, not its absence]]
- [[Two blind model transcribers agree where both are wrong - agreement is not a reference]]
- [[Comanda record eyeball check against the print 2026-11-20]]
- [[A blind is a property of the channel not of the dataset]]
- [[MOC - Historiography and method]]
- [[MOC - ERC Synergy Grant]]
- [[MOC - HistorEE]]

## Source

`HistorEE_codebooks` at commit `4ba78b0`: `datasets/*/data.csv` (counts of `source_read` and `coder`), `datasets/organizational_forms/codebook.md` (definition of `source_read`), `scripts/audit_text_layer.py`, `records/RULINGS-date-census-madurell-2026-12-18.md`, `CONTRIBUTING.md` (cell review). Tool behaviour observed in the session of 2026-12-18. Lighthouse failure mode 10 from `docs/FALSE_POSITIVES.md` at commit `c65be885`, as summarised in the Gödel/Lighthouse note.
