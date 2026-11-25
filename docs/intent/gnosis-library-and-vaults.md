# Intent: gnosis library and named vaults

Confirmed by user 2026-11-25 (interview). Spec: docs/spec/gnosis-library-and-vaults.md

## Problem

One gnosis vault serves both worklab and homelab. Any site crawled for home use (game docs, trading, hobby tools) ends up in the vault carried to work. Today pine-script-docs, codeburn, codeburn-repo, codeburn-site already ride along in every `sources=all` run.

## Statement of intent

- Outcome: a committed library of converted sites plus named vault recipes. A build turns one recipe into a self-contained, versioned zip ready for gnosis to ingest.
- Library: library/<subject>/ committed to git. Stable paths, .md content, _subject.json per subject (source URL, version, last_checked, last_changed, capture method). Filled first by one full crawl run. snapshots/ stays as raw input for hand-captured subjects.
- Recipes: gnosis-vaults/<name>/recipe.md = purpose + subject list. worklab = strict allowlist (16 subjects). homelab = everything. A recipe is the only way a subject enters a vault. Future vaults = new folder.
- Build: build-vault.yml takes a vault name, assembles the recipe's subjects, generates the root index.md, rewrites links to subjects outside the vault as absolute URLs, validates, zips with by-subject/ at the zip root and .md files only, uploads with archive: false.
- Zip name: gnosis-vault-<name>-<YYYY.MM.DD.N>.zip, 30-day retention. Name, version and commit stamped in the root index.md. Build report gives the ingestable .md count. Nothing built is committed.
- Deploy (printed by the skill, run by the user): back up C:/projects/vault, empty it, unzip, gnosis-mcp diff /docs, ingest /docs --embed, --prune only with user OK, check total_docs against the report.
- Interface: an agent skill that works fully from a cloud session. It asks which sites to add, whether to put them in vaults now or later, and which vault to build. It edits sources.json and recipes, then triggers Actions. Library and recipe changes arrive as a PR; builds return a download link. No local dependencies.
- Rules: new root CLAUDE.md with project rules only. Working style comes from claude.ai preferences (verified: they reach cloud sessions).
- Staleness: deferred (user, 2026-11-25), not part of the initial refactor. _subject.json still records last_checked and last_changed so a check can be added later.
- User: the repo owner, from any agent (cloud or homelab). Worklab servers only ever receive the worklab zip.
- Success: game docs never reach the worklab vault. Any vault rebuilds from the repo with no network access. Every zip names its vault and version.
- Constraint: stdlib Python. Reuse sync.py and validate.py. Paths stay stable: gnosis uses the path relative to /docs as the document identity.
- Out of scope: the staleness check (deferred); migrating today's C:/projects/vault and by-subject/homelab/ (back up before the first deploy); editing the homelab runbook or the Bifrost skill; scheduled crawls; keeping old library versions (git history covers it); changes to gnosis-mcp; how the zip reaches worklab servers; copying working-style rules into the repo.

## Facts gathered

- gnosis-mcp v0.17.5 source (the version in the homelab container): the ingest root is searched at any depth for .md .txt .ipynb .toml .csv .json (plus .rst/.pdf if those libraries are installed). No required layout or index.md. Document identity = path relative to the ingest root. Nothing is skipped by name (underscore and hidden files are ingested). Files under 50 chars are skipped. category = frontmatter, else the parent folder name. Link targets are stored verbatim; http targets are ignored. Unchanged hash = skipped. --prune deletes DB docs not under the root; --wipe empties the whole DB.
- actions/upload-artifact v7: archive: false uploads one file unzipped; the artifact name = the file name. retention-days is 1 to 90.
- Homelab: container gnosis-mcp, image rcamarda390/gnosis-mcp:0.17.5-v4-pg, Postgres, mount C:/projects/vault -> /docs (read-only). Current ingest command: MSYS_NO_PATHCONV=1 docker exec gnosis-mcp gnosis-mcp ingest /docs --embed. Rule: never --prune or --wipe without asking.
- Worklab: ingest procedure, transfer path and content policy are unknown. Not blocking.
