# Progress: library + named vaults (spec: gnosis-library-and-vaults.md)

Status 2026-11-25: rollout done on main. Code (PR 37), airflow fence fix (PR 42), full library sync (PR 44) merged.

Done:
- sync.py -> library/, _subject.json, checked/changed dates, dead inbound link fix
- build_vault.py, validate.py (DVS_VAULT, md-only), configure.py (ADD_TO_VAULTS)
- recipes worklab (16-subject allowlist), homelab (- all); .gitignore
- workflows (docs-sync add_to_vaults, build-vault), CLAUDE.md, SKILL.md, README, tests (selfcheck, vaultcheck)
- library: 20 subjects, 11663 .md
- build-vault 2026.11.25.1: homelab 11664 files, worklab 10060 files (library + index.md), validate passed on both
- airflow "Connections & Hooks" moved upstream to authoring-and-scheduling/connections.html: sources.json updated; sphinx 404 now reported as 404

Next:
- homelab: user deploys gnosis-vault-homelab zip (back up, empty, unzip, diff, ingest --embed; no --prune without OK). Expect total_docs 11664.
- worklab (next week): desktop download -> verify SHA256 -> manual copy to server -> unzip into mounted folder -> docker exec diff / ingest. Expect total_docs 10060. Confirm embedding model is available offline.
- build-vault summary always prints homelab deploy steps; make it vault-specific before worklab deploy.
- next docs-sync (sources=airflow) picks up the moved connections page; rebuild vaults after merge.

Open: staleness check (deferred until after rollout); agent-rules/gnosis-mcp.md hardcodes subject list.
