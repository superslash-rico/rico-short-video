# Rico video Skill public distribution

- This is a public distribution repository. Never add private templates, credentials, account receipts, internal course data, user media outside the explicitly approved, hash-pinned distribution assets in docs/PUBLICATION.md, local user paths, or private project history.
- Preserve the three input modes, the current user's explicit publication authorization, and explicit-completion-only archival cleanup. Rico's approval of a final video authorizes submission to his confirmed accounts under skills/rico-short-video/references/publishing.md. Other users follow their own authorization.
- Update public references separately from each machine's cache/account state. Third-party media remains official URLs; downloads are explicit and local.
- Before release run tools/check_public.py, unit tests, and scripts/test_closeout.py. Check actual staged content and history, not only the working directory.
- Public pushes/releases and outward messages require the current user's authorization. Do not assume task feedback authorizes public disclosure.

## Main branch

- Maintain this Skill on `main` only. Before editing, check local changes and fetch the remote. Fast-forward when possible. Preserve any divergent work and reconcile it on `main` without force-pushing.
- For each approved public update, review the exact diff against `docs/PUBLICATION.md`, run the checks above, and sync `main` in the same task. Verify that the installed Skill matches the tracked files, local and GitHub commit IDs agree, and only `main` remains on each side. Report any pending changes or failed sync.
