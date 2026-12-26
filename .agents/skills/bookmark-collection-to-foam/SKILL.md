---
name: "bookmark-collection-to-foam"
description: "Turn an online collection, finding aid, digital archive or book list (the page open in the browser, or a URL the user gives) into a reference note in the HistorEE_vault Foam vault, linked to its MOCs."
metadata:
  version: "2026-12-05"
  canonical: "HistorEE_vault/.agents/skills/bookmark-collection-to-foam"
---

# Bookmark an online collection into the Foam vault

The input is the page the user points to: the tab open in their browser where your environment can read it, otherwise a URL they give. It is a digital collection, archive portal, finding aid, or list of books or documents. The output is one note in the vault's `notes/` folder (the maintainer's clone is `~/GitHub/HistorEE_vault`), written to the vault's own conventions and linked from the right MOC. The vault's rules override anything below if the two disagree.

**Environment.** This procedure is written for any coding agent and names operations, not tools. If `references/env-<your environment>.md` exists in this skill's folder (`env-claude-ai.md`, `env-claude-code.md`, …), read it for the concrete tool calls. It changes how you do a step, never what the step is; where the two seem to disagree, this file wins.

## 0. Preconditions

- **Repo access.** You need write access to the vault clone. If you lack it, ask for it once. If it cannot be given, build the note anyway and deliver it as a file, then tell the user which folder it goes in.
- **Read the rules every run; don't rely on memory.** Read `AGENTS.md` and `tags.md` at the repo root. They define the frontmatter schema, the controlled tags, the blank-line rules, the voice and the reserved words.

## 1. Decide what kind of note this is

- **Institution/collection note.** The page describes a repository or a digital collection as a whole: holdings, size, access terms, licence. Model it on the existing notes such as `Toyo Bunko and the Digital Silk Road - the expedition library not the finds.md` and `British Library - the Stein collection.md`.
- **Item-list note.** The page lists books, volumes or documents. The value is the per-item archival data: call number, DOI, viewer link, what the item contains. Model it on `Silk Road in Rare Books - the thirty-three volumes behind the DSR essays.md`.

Both kinds are infrastructure: `type: reference`, `tags: [archives]`, `project: infrastructure`, `status: seed`, `created: <today>`, and a `source-session:` slug. **Never put a concept tag on these notes, and never put `archives` on an argument note** (see `tags.md`).

## 2. Check for duplicates and find the hub

- Grep `notes/` and `mocs/` for the institution, the domain and key names. If a note on the institution already exists, the new note complements it and links to it. Don't restate what it says. If the page adds nothing new, say so and ask before writing.
- Pick the regional MOC (`mocs/MOC - <Country/Region> archives.md`) and any thematic one. List `mocs/` rather than guessing names. Every wikilink must resolve to an existing basename. Check with `ls notes | grep -i`.

## 3. Extract from the page

1. Read the page's visible content.
2. Pull its link structure: item titles with their hrefs, and identifiers in the URLs (call numbers, shelfmarks, record IDs).
3. **Follow item and metadata pages for bibliographic data.** List pages often carry only translated titles. Read each item's own page and look for metadata tables, DOI blocks and IIIF manifests. Where you drive a browser, fetching same-origin pages from inside the source tab and parsing them there is usually faster than opening each one; where you can only fetch URLs, fetch the list page and each item page directly.

Browser and fetch tools each have quirks (truncated output, blocked query strings, tabs that vanish). The environment note lists the ones met so far.

## 4. Write the note

- **Title and filename**: an argument-shaped title in the vault's style, `<Name> - <what it is, sharply>`. Spaces are allowed, and the frontmatter `title` matches the filename. Use an em dash in the H1.
- **Opening**: one or two bold sentences saying what the collection is, its size, and what it is good for *for this project*. Voice: forensic, dense, no hedging (per `AGENTS.md`).
- **Per item**: author with the original-language title in italics (plus CJK characters where relevant), place, year; call number or shelfmark; viewer link; DOI as a link; then one bullet listing contents or plates. For multi-volume sets, one bullet per volume. Archival tags and orientation only, no interpretive glosses.
- **Patterns**: give URL patterns (viewer, IIIF manifest, metadata page) once, as inline code.
- **Flags**: mark anything unverified, second-hand or queried by the source with ⚠️. Record source metadata errors you corrected in a short section. Never smooth over an uncertain date or attribution.
- **Closing sections**: `## Links` (MOCs first, then related notes) and `## Source` (page title, URL without protocol, date read, and which pages the metadata came from).
- **Formatting**: a blank line after every heading, before every list, and between the frontmatter and the H1. Put a blank line between an entry's paragraph and its bullets.

Write the file to `notes/<filename>.md` in the vault clone (where you cannot write there directly, write it elsewhere and copy it in, as the environment note describes). Check it with a short script: headings followed by a blank line, lists preceded by one, the item count matching the page, and the collection count matching the DOIs/call numbers. Then run `python3 scripts/validate_vault.py`.

## 5. Link it in

Edit with a python read-modify-write that asserts its anchor occurs exactly once, never a re-typed file. Add:

- a bullet in the relevant MOC, beside the institution's existing entry if there is one;
- a line in the Links section of the existing institution note, if there is one.

Don't rename, move or delete anything. Don't touch `.git`: the user commits in VS Code.

## 6. Report

Two or three sentences: the filename and folder, which notes now link to it, and any ⚠️ flags. List the vault files modified since you started (by modification time; never by running `git`) and mention any you didn't touch, so the user checks them before committing.