---
title: Shimai deeds - OCR pilot and print check 2026-12-09
type: reference
tags: [tooling, ocr, kuzushiji, sea-loan, provenance]
project: HistorEE
source-session: shimai-deeds-ocr-print-check-2026-12-09
database: [loss_mitigation_forms]
created: 2026-12-09
status: seed
---

# Shimai deeds - OCR pilot and print check 2026-12-09

The six Japanese Shimai deeds of the `kaijogin` pass were run through NDL古典籍OCR-Lite, corrected by hand, and checked against Matsutake in print, the day after the pass was applied. It was the test that [[Kuzushiji OCR - the NDL and CODH stack]] asked for, on *komonjo* rather than books. It also turned up a Matsutake book the pass had not had.

## What was done

- **OCR.** NDL古典籍OCR-Lite v1.4.3, the macOS desktop app, driven by Claude through computer use. Input: the museum images of 2003B00122, 00124, 00131, 00132, 00137 and 00138, copied from ZoteroFiles to `~/ocr/nagegane-fukuoka/`. Six images in 6.8 seconds.
- **Correction.** Each draft was read against enlarged crops of its image.
- **Print check.**
  - Matsutake 1989a doc. 11 and 1989b docs 24–25 cover 00122, 00138 and 00137.
  - His book of 1989 covers the other three: 『投銀（なげがね）（冒険貸借）と海事金融』, read through [[NDL transmission service for individuals - the residency wall]]. Its p. 33 prints their operative text, and its Table 2 lists all fourteen Japanese deeds.

## What it showed

- **The OCR is a finding aid, not a witness.**
  - Dates right in all six, and the sea clause found in all five deeds of 1625–1633.
  - But it lost a whole line in 00131 (ship and destination), and duplicated lines in 00138.
  - It produced errors that read as good Japanese: 壱わり増 as 壱貫増, a *kakoi* of 10% made 50%; 嶋井 as 酒井.
- **The corrector is fallible too.** The hand correction overrode a right OCR reading three times: しやむろえ, 若船共ニ, かわちや. It also "corrected" the deeds' own 喜朝 to 帰朝. Print settled all four. See [[Two blind model transcribers agree where both are wrong - agreement is not a reference]]: here the second reader was the error.
- **The 1631 deed went to Cambodia, not Cochinchina,** on 橋本十左衛門's ship: 「右之銀子，橋本十左衛門殿より，かほちやえ持渡り申」 (Matsutake 1989c, 33).
- **The 1623 proviso is about the inner loan.** It reads 「但荒木惣右衛門の船ニ海上申候」, so it is not a disclaimer toward Shimai, and Matsutake's reading of doc. 11 stands. The Takagi deeds of 1633 use the same pass-through wording (「我等銀子同前ニ…かし」, repaid 請取次第), and do carry 「海上之儀ハ不存候」 toward Shimai. That is one contrast between two dates, not a trend.
- **Three Matsutake works, not two.**
  - The 1988 Nagasaki monograph (`8JDBJD35`) became Part 1 of the 1989 book (`BHJ6BFZD`).
  - Oka cites «Matsutake 1988» with the book's title.
  - The pass recorded three deeds as «not printed by Matsutake», which is true of the articles only.

## What changed in HistorEE_codebooks

- **`records/COLLATION-kaijogin-matsutake-book-2026-12-09.md`.**
- **Notes-only recodings:** `LM-R0161` (`RB2`: COUNTS 4 → 6) and `LM-R0162` (`VF1`: caveat resolved). No value moved.
- **`references/works.csv`** gains Matsutake 1989c.
- **Logbooks 2, 4 and 5**, 2026-12-09.

## Still open

- **2003B00122's sender.** The museum has 勝野二郎右衛門, Matsutake 勝野又左衛門, and the image leans to 二郎 at medium-low confidence.
- **2003B00132:** 丸 against 尾.
- **2003B00124:** the first glyph of 「?さ付」, and 御朱印〔船〕, which the image shows and Matsutake's print omits.
- **All of these need a larger museum image**, under its image-use procedure.
- **2026-12-14: the museum published high-resolution scans** (4254–8915 px wide, from film) in its database, at MS's request. Read on screen, not downloaded:
  - 御朱印船 confirmed in 2003B00124;
  - 2003B00132 leans 力尾 (medium);
  - 2003B00122 leans 又左衛門 (medium-low; no separate 右), reversing the lean of 2026-12-08;
  - the first glyph of 「?さ付」 reads つ as written.
  
  None of these readings is independent. The records now carry NoC-CR. The museum's own terms: research is viewing in its database; publishing an image needs an application. HistorEE_codebooks `records/COLLATION-kaijogin-fukuoka-hires-2026-12-14.md`.

## Links

- [[Kaijogin coding and application 2026-12-08]]
- [[Kaijogin is one Nagasaki custom written in three formularies]]
- [[Kuzushiji OCR - the NDL and CODH stack]]
- [[The OCR text layer evidences a clause's presence, not its absence]]
- [[MOC - Japanese archives]]
- [[MOC - Digitisation and text recognition]]
- [[MOC - HistorEE]]
