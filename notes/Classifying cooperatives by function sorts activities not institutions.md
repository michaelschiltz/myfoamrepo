---
title: Classifying cooperatives by function sorts activities not institutions
type: reference
tags: [coding-ontology, comparative-concept, similarity, risk-sharing, comparative]
project: HistorEE
source-session: coding-categories-rationale-2026-12-09
database: [loss_mitigation_forms, organizational_forms]
created: 2026-12-09
status: seed
---

# Classifying cooperatives by function sorts activities not institutions

Fauquet, Georges. 1939. "The Diversity of Co-operative Institutions and Their Classification." *International Labour Review* 39 (4): 435–458; reprinted in *Annals of Public and Cooperative Economics* 15 (3): 528–549, `10.1111/j.1467-8292.1939.tb00901.x`. Zotero `M3JMGA4X`, in subcollections 5 and 6 of `HistorEE — coding categories and their legitimation`. **Read in full on 2026-12-09 in the *Annals* reprint; pages below are the reprint's.** The text layer is OCR; the quotations below were checked against the page images.

Fauquet ran the ILO's Co-operative Service from 1920 to 1933 and wrote this while the ILO was compiling international totals of cooperative societies. It is the earliest statement I know of the problem the census's design answers, met in practice rather than argued from the desk.

## The argument

- **Definition (529).** A cooperative joins an association to an enterprise: the members expect the enterprise to meet a need they share, and they bear its risk. Cohesion requires that the membership be homogeneous, not absolutely but with respect to the functions given to the joint enterprise.
- **Two orders of diversity (530, 544).** The milieu the members come from (urban or rural, which social group) and the functions the cooperative performs.
- **Function is the wrong primary key (544–545).** More than half of existing cooperatives perform two or three typical operations, from foundation or as they grow, so a scheme by function (production, marketing, service, labour) separates "not so much between types of co-operative institutions as between types of co-operative activities" (544). Function serves theoretical analysis: it explains why surpluses, and in some societies liability, are divided in proportion to each member's transactions. For classifying institutions it is secondary. Milieu and social group come first, because a classification that follows economic history and human geography is not upset by hybrid forms (545).
- **"Service" is a bad category (540).** The goods/services split fails on housing societies that sell or let, on bakeries whose members cannot supply enough flour, and in any case every cooperative relation to its members is one of service and user.
- **Three kinds of classification (543–544):** theoretical, built as instruments of analysis; descriptive-historical, which refuses to simplify; and tendentious, built to support a preconceived theory and carrying valuations.
- **Statistical classification is a compromise (545)** between counting everything and classifying everything. The ILO's 1934 compilation merged national headings into four wide groups, consumers', housing, occupational other than agricultural, and agricultural, with a fifth, "various", for about one per cent that fitted none (547, quoting ILO 1934).
- **Hybrids are handled by conventions (548).** The principal obstacle to comparison is the frequency of hybrid and transitional forms. It can only be overcome by recourse to conventions "which the statistician bears in mind when interpreting the heading", and the essential is that the same conventions be adopted internationally.
- **Self-classification (549).** The way cooperatives group themselves into federations expresses their affinities: "In fact they classify themselves."
- **The mutual-aid type (542–543)** is defined by a bond between members whose economic relation to the common undertaking differs at any moment or over a period. Credit societies (members move between borrower and depositor), Canadian "beef rings" (each week one member supplies a beast, divided by fixed rule), and mutual insurance, where the insured is not a serial number: his position, his character and his fellow members' opinion of both enter the evaluation of the risk and of the damage. The bond is not purely economic.

## What it does to the instrument

**It supports coding characteristics rather than assigning types.** Fauquet's finding is that monothetic types by function fail on hybrids. The census assigns no form to a functional type: each form is a profile, so a society that lends, buys and insures carries all three. This answers his obstacle in a way his statistics could not, because a profile needs no choice between headings ([[Components cut across facets and only components carry a comparison]], [[Typology and character coding literature]]).

**His conventions are the declared component sets.** A convention fixed in advance and shared by every classifier is the position of [[The component sets are comparative concepts not descriptive categories]], arrived at from statistics in 1939 rather than from linguistics in 2010. Rules 1, 2 and 5 of `CHARACTER-CODING.md` are such conventions.

**His "various" group is `.NV` at the level of the cell.** A small residual, reported, is better than a misfit forced into the nearest heading (codebooks, `records/RULINGS-instrument-gaps-2026-12-09.md`, ruling 1).

**His federations are the `term` columns.** How a tradition groups its own institutions is evidence about them. The type vocabularies' `term` and `term_romanised` record the tradition's name; a tradition's own grouping of forms has no column yet.

**His mutual-aid type maps onto characteristics already coded:** beef rings onto `PY1` `rotation` and `PY2`; peer evaluation in mutual insurance onto `VF1` `communal-attestation`; the terminating building society (533), which dissolves once each member has had his loan from the joint fund, onto the duration characteristics `DR1` and `DR2`.

## Where it cuts against the instrument

**Fauquet would put milieu first, and the WP1 set leaves it out.** Milieu is coded as `MB1` (kinship, locality, occupation, confession, contract, territorial-subject), but `MB1` is `none`. The answer is his own distinction: the component sets are a classification of his first, theoretical kind, built to test what the theory predicts from mechanism, and he allows function its place in theoretical analysis. The price is that the census cannot borrow his authority for describing institutions, and that a similarity found on WP1 may track milieu rather than mechanism. **Ruled by MS on 2026-12-09:** rule 5 of `CHARACTER-CODING.md` gains a third sensitivity test for WP1 claims, which must hold on pairs that share `MB1` and on pairs that do not (codebooks, `records/RULINGS-wp1-concept-and-milieu-2026-12-09.md`, ruling 2). A test, not a component: moving `MB1` into WP1 would claim that the theory predicts from milieu.

**Homogeneity of membership is his condition of cohesion,** and the census has no characteristic for it. `MB2` records whether membership is closed, not whether members are alike in what they ask of the fund. Not proposed: one source does not warrant a characteristic ([[Count degrees of freedom not cells]]).

## Leads

- International Labour Office. 1934. "An Attempt to Compile International Statistics of Co-operative Societies." *International Labour Review* 29 (6): 866–886. Zotero `E3LJ2NCD`. Not yet read; known through Fauquet's quotation.
- Šalčius, Petras. 1936. Report on the classifications of co-operative institutions, Fourth Session of the International Institute for Co-operative Studies, Budapest, October 1936; *Revue des études coopératives*, October–November 1936. Zotero `LNVAQLQG`, `metadata-unverified`: title, volume and pages unknown. A critical survey of the classifications in use in the 1930s.
- The ILO's tables of 1939 that adopted the sub-groups Fauquet's editor lists (548 n. 1), among them a separate group for urban and rural cooperative mutual insurance: *International Labour Review* 40 (2) and 40 (3), "Co-operative Societies throughout the World: Numerical Data". Not filed.
- **Candidate forms for `loss_mitigation_forms`:** the terminating building society and the beef ring. Neither is coded; both are rotation forms outside East Asia, which is where the census's rotation evidence now sits ([[Kye is not a ROSCA and the equation is an artefact of comparison with mujin]]).

## Links

- [[MOC - The coding instrument and its rationale]]
- [[Coding categories and their legitimation literature]]
