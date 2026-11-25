# gnosis-web-crawl: project rules

Crawl doc sites into a committed library, build named gnosis-mcp vaults from recipes. Full commands and agent flows: SKILL.md. Design: docs/spec/gnosis-library-and-vaults.md.

```
library/<subject>/      converted markdown, committed. One folder per sources.json entry
gnosis-vaults/<vault>/  recipe.md only: which library subjects the vault holds
build-vault workflow    recipe -> gnosis-vault-<vault>-YYYY.MM.DD.N.zip artifact (30 days)
```

- A subject enters a vault only through its recipe. worklab is a strict allowlist: never add a subject to worklab unless the user names it for worklab. homelab is "- all".
- Never commit build output (build/, zips, a vault/ folder). Vaults are rebuilt from recipes.
- A vault ships .md files only. gnosis ingests .json/.txt too, so _subject.json and other non-.md files must never reach a zip.
- Paths stay stable: no dates or versions in file or folder names. gnosis keys documents on the path relative to the ingest root.
- Never suggest gnosis-mcp ingest --prune or --wipe without asking first and saying what it deletes (--prune: DB documents with no file under the root; --wipe: the whole DB).
- Deploy steps run on the user's machine. Print them; do not claim to have run them.
- Before merging code changes: python3 tests/selfcheck.py, python3 tests/vaultcheck.py, and on real data python3 scripts/build_vault.py _all && python3 scripts/validate.py.
