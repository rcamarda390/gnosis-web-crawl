# Progress: library + named vaults (spec: gnosis-library-and-vaults.md)

Branch: claude/sleepy-cerf-xepgfk

Done:
- sync.py -> library/, _subject.json, checked/changed dates, dead inbound link fix
- build_vault.py, validate.py (DVS_VAULT, md-only), configure.py (ADD_TO_VAULTS)
- recipes worklab, homelab; .gitignore

Done also: workflows (docs-sync add_to_vaults, build-vault), CLAUDE.md, SKILL.md, README, tests (selfcheck, vaultcheck). Real-data check: 4 snapshot subjects -> homelab zip ingested by gnosis-mcp 0.17.5 (1378 docs = report count; new version re-ingests index.md only)

Done also: subagent reviews (Haiku install check PASS; Sonnet review: 9 findings fixed with regression tests, frontmatter-count finding disproved against gnosis ingest.py:1141, zero-page _subject.json skipped)

In progress: code PR -> merge -> rollout

Next (rollout): merge code PR -> run docs-sync sources=all full=true on main -> merge library PR -> run build-vault worklab + homelab -> check zip -> user deploys homelab
