# bookmark-collection-to-foam in Claude Code

Tool calls only. The procedure is `SKILL.md`; nothing here changes a step.

- **Vault access.** Start the session in the vault clone, or add it with `--add-dir`.
- **Reading the page.** Claude Code sees the user's browser only if its Chrome integration is enabled; otherwise ask for the URL. `WebFetch` returns a model's summary of a page, not its markup, and drops fields you did not ask for; for call numbers, DOIs and viewer links, ask it for those fields explicitly and check each one against the item page.
- **Writing and linking.** Write the note directly into `notes/`; edit the MOC with a python read-modify-write through the Bash tool; then run `python3 scripts/validate_vault.py`.
