---
title: The facet codes are an anatomy and carry no theory
type: permanent
tags: [coding-ontology, character-independence, provenance]
project: HistorEE
source-session: coding-categories-rationale-2026-12-09
database: [organizational_forms]
created: 2026-12-09
status: seed
---

# The facet codes are an anatomy and carry no theory

The two-letter prefixes of `organizational_forms` are filing addresses. Each abbreviates the facet a characteristic sits in, and the facets are a rough anatomy of an organizational form: what it is in law, what its assets are shielded from, how long it lasts, what its capital does, who bears loss, who belongs and decides, what it is for, and what contract constitutes it. Nothing comparative may be read off them.

| Prefix | Facet | Characteristics |
|---|---|---|
| `LP` | legal-personality | `LP1`–`LP3` |
| `AP` | asset-partitioning | `AP1`–`AP4` |
| `TS` | temporal | `TS1`–`TS4` |
| `CI` | capital | `CI1`–`CI5` |
| `LR` | liability-risk | `LR1`–`LR6` |
| `MG` | membership-governance | `MG1`–`MG4` |
| `FP` | function-privilege | `FP1`–`FP4` |
| `CF` | contractual-form | `CF1`–`CF3` |

## Provenance

The eight facets and their prefixes were laid down in the design session of 2026-07-29, which opened the dataset at thirty-one characteristics across eight facets ([[The morphological matrix is dictated by the shape of the feature space]]; codebooks logbook 1, 2026-07-29). **The division was proposed by the assistant.** MS, new to datasets of this kind at the time, left it to the assistant and accepted it (MS, 2026-12-09). The logbook entry records that day's layout decisions (long/tidy storage, `1`/`P`/`0`, `.NA` kept apart from `.NR`, value orthogonal to confidence) and marks them "pending MS ratification"; MS ratified them on 2026-12-09, leaving the `enum` question open (codebooks logbook 1, 2026-12-09, which also writes the facet rule into `CHARACTER-CODING.md` as rule 4). **It records no reason for cutting the facets where they are cut, and none is supplied here after the fact.** The defensible position is the one this note takes: the facets were never asked to carry an argument, so their carving needs none.

## Three consequences

**Numbering records order of entry, not proximity.** `LR6 coupling symmetry` was added during the ʿisqa pass in August 2026, when `LR2` read "coupled" for the *qirāḍ*, the *commenda* and the *ʿisqa* alike; that is why outcome coupling is `LR2` plus `LR6` and not two neighbours. `CI5` was split out of `CI1` on 2026-10-11 (logbook 1). The census now has thirty-three characteristics. Adjacent codes say nothing about related questions.

**One facet name is not neutral.** *Asset partitioning* is Hansmann, Kraakman and Squire's term (2006), so the facet label imports their account of what organizational law does. That account is adopted deliberately ([[Entity-shielding]]), but a referee who objects to it will find it in the vocabulary's file structure before reaching any argument.

**A grouping by facet is not a weighting.** Summing or clustering within a facet asserts that the facet's characteristics matter equally and together, which is an undeclared weighting. The only grouping that licenses a comparison is the declared component set, which cuts across the facets: see [[Components cut across facets and only components carry a comparison]].

## Links

- [[Components cut across facets and only components carry a comparison]]
- [[The morphological matrix is dictated by the shape of the feature space]]
- [[Count degrees of freedom not cells]]
- [[Typology and character coding literature]]
- [[MOC - The coding instrument and its rationale]]
- [[MOC - HistorEE]]

## Source

`HistorEE_codebooks`: `vocabularies/organizational_form_characteristic.csv` (column `facet`); logbook 1, entries 2026-07-29, 2026-10-11; CHANGELOG, the `LR6` entry. Hansmann, Kraakman & Squire, "Law and the Rise of the Firm", *Harvard Law Review* 119 (2006): 1333–1403. Provenance of the delegation: MS in session, 2026-12-09.
