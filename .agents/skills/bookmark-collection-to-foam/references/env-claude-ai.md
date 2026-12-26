# bookmark-collection-to-foam in claude.ai (chat linked to the maintainer's computer)

Tool calls only. The procedure is `SKILL.md`; nothing here changes a step.

- **Vault access.** Call `get_device_info`. If `~/GitHub/HistorEE_vault` is not among the connected folders, request it once with `device_request_folder_access`. If the chat is not linked to the computer, build the note anyway, send it as a file, and say which folder it goes in.
- **Reading the page (Claude in Chrome).** `get_page_text` on the user's tab for the visible content; `javascript_tool` for the link structure. Fetch same-origin item pages with `fetch()` from inside the source tab, parse them with `DOMParser`, and read fields with `textContent` (not `innerText`, which is empty on parsed documents).
- **Browser-tool quirks.**
  - **Chunk the output.** Output over roughly 1–2k characters is truncated. Stash results in `window.__x` and return them in slices.
  - **Strip query characters.** Output containing `?`, `&` or `=` can come back `[BLOCKED: Cookie/query string data]`. Replace those characters, or return only the fields you need.
  - **Prefer the user's tab.** Tabs you open may drop out of the tab group mid-task, so run fetches in the user's own tab where possible. Close any tab you opened.
- **Writing the note.** Write it to `/mnt/user-data/outputs/<filename>.md`, check it there, then `device_commit_files` (stagedPath → `~/GitHub/HistorEE_vault/notes/<filename>.md`). Run `validate_vault.py` with `device_bash`.
- **Linking it in.** The MOC and institution-note edits are a python read-modify-write run with `device_bash`.
