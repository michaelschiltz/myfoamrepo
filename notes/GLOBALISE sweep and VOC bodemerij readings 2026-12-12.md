---
title: GLOBALISE sweep and VOC bodemerij readings 2026-12-12
type: reference
tags: [sea-loan, bottomry, htr, verification, provenance]
project: HistorEE
source-session: globalise-sweep-2026-12-12
database: [loss_mitigation_forms]
created: 2026-12-12
status: seed
---

# GLOBALISE sweep and VOC bodemerij readings 2026-12-12

A sweep of the GLOBALISE portal and corpus for HistorEE material, then an open reading pass on the VOC's letters from Japan that describe sea loans, after the blind `kaijogin` coding of 2026-12-08 had been applied. The full write-up is the claude.ai Project doc `claude/globalise-sweep-2026-12-12.md`; the codebooks record is `records/COLLATION-kaijogin-voc-globalise-2026-12-12.md` (logbook 5, 2026-12-12). Zotero: *Estado da Índia (Goa–Macau–Nagasaki) / 1 VOC letters on bodemerij at Japan, 1614–1683 (GLOBALISE): scans and readings* (`E75L9G3Q`), eleven manuscript items with fourteen scans.

## Access

- **The MCP server is the working route.** `https://mcp.globalise.nl/mcp` (prototype 0.1.0, read-only, no login, 60 requests a minute) is a claude.ai custom connector since 2026-12-12. It searches the transcriptions by period spelling, locates a passage on its scan, returns the page text and a crop of the hand. The portal's search API is undocumented; DataverseNL refused MS's IP as a bot the same day, so the bulk transcription deposits are unchecked.
- **The image server** (Nationaal Archief IIIF) refuses any request that would scale a region up: ask for `full/,4000` on a portrait page, not `!4000,4000`.
- What is and is not in the corpus, and the licences: [[VOC digital corpus - what is online and on what terms]], updated today.

## What the corpus holds for the project

- **Sea loans at Japan in Dutch eyes.** Twenty documents with *bodemerij* written at Japan, 1614–1688; eleven read on the scans. The Portuguese as borrowers (Specx 1616; Caron 1639, with 35–40 per cent and a court order withdrawing redress), Chinese borrowers in default on Japanese money (Caron 1640), a magistrate placing brewers' money on bottomry with Chinese Tonkin junks (1672), lenders refusing a Chinese builder for fear of Dutch capture (1665), the Company as lender (Specx 1614, 60 per cent) and as advised borrower (Nuijts 1633). Every document calls the Japanese and Portuguese contracts *bodemerij*. See [[The bakufu withdrew legal redress from sea loans to foreigners]].
- **A creditor-limb witness.** The Zeeland Chamber's copies of the civil rolls of the Raad van Justitie in Batavia (inv. 9224–9282, 9329–9331; 849 documents, 1630s–1780s), 265 with *preferent-*, two 1650s rolls ranking a bottomry creditor in an estate. Unread beyond snippets; whether the rolls state reasons decides their value, as for [[Desolate Boedelkamer - Amsterdam]].
- **Custodial funds lending at interest.** The weeskamer (8,160 documents; *staatrekeningen* of Colombo 1787–92) and the diaconie, the Dutch counterparts of the Macau Misericórdia and the Manila *obras pías*.
- **A Batavian tontine**, 1740s–60s, with printed conditions sent home in 1746.
- **Noted only:** the Amfioen Sociëteit (1745), the Taiwan *congsias* (labour gangs under the revenue farms, 1640s–60s), the Surat bottomry of the 1680s–90s exposed by the Van Rheede inquiry, and the Company's *wissels*.
- **A denominator.** The *Dutch-Asiatic Shipping* enriched dataset gives voyage losses on the routes the quoted premiums priced.

## What went wrong, and the rule it gives

Both readings first made from search snippets were wrong on who lent and who borrowed, and two term counts were noise (*respondentie* split from *cor-*; *assurantie* as promise). See [[GLOBALISE moves the HTR question from transcription to reading]].

## Blind economy

This session read the `kaijogin` records and the GLOBALISE readings after the batch was applied. It prejudices any later blind coding by this chat of `kaijogin`, `kotozutegin`, the sea-loan family, a tontine, and orphan-chamber or church-fund lending (logbook 4, standing table).

## Links

- [[Batavia civil rolls sample 2026-12-12]] — the creditor-limb sample (recommendation 3), done the same day
- [[The Batavia court ranked creditors without giving reasons]]
- [[Estado da India sweep and sea-loan sources 2026-12-06]]
- [[GLOBALISE removes the HTR question for the VOC and leaves it standing for the EIC]]
- [[VOC digital corpus - what is online and on what terms]]
- [[Amsterdam notaries drafted ship-pledged and goods-pledged bodemerij as one instrument]]
- [[MOC - Dutch archives]]
- [[MOC - Japanese archives]]
- [[MOC - Risk-sharing vs risk-pricing]]
- [[MOC - HistorEE]]
