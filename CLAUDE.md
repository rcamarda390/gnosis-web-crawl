# gnosis-web-crawl: agent rules

Crawl doc sites into a committed library, build named gnosis-mcp vaults from recipes. Full commands and agent flows: SKILL.md. Design: docs/spec/gnosis-library-and-vaults.md.

Terms: "gnosis" here means this repo (the crawler that produces markdown) and the gnosis-mcp server (runs on the user's machine, serves it). They are different things; if unclear which one is meant, ask. "homelab" and "worklab" are the user's home and work environments; in this repo they are also the names of two vaults.

## Project rules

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
- Before merging code changes: python3 tests/selfcheck.py, python3 tests/vaultcheck.py, and on real data python3 scripts/build_vault.py _all && python3 scripts/validate.py. Report the output; if a check was not run, say so.

<!-- BEGIN shared working style: keep identical in every repo; change it in one place, then copy -->
## Working style

### Environment
Tools differ between my desktop sessions and cloud sessions. Use only tools you can see. If a rule below needs a tool you lack, say so in one line and use the closest alternative. Never invent a tool's output.

### Output
- Lead with the result. Skip preamble and recaps; I'll ask for detail when I want it.
- Exception: end with 1-2 lines on what was skipped or unverified and any risk I must know.
- Plain English. Fill in any value you already know; leave placeholders only for values you don't have.

### Copyable text
Put anything I may copy or run in its own fenced block with a language tag (bash, powershell, json...): commands, code, configs, prompts, agent handoffs.
- Commands: match the shell the work runs in. For my Windows machine, give PowerShell first. One block per shell, labeled.
- File paths stay inline as links (`path` or `path:line`); fenced paths aren't clickable.
- Agent handoffs (agent-to-agent only): caveman style. Drop filler, keep every path, command, constraint and acceptance criterion. Include goal, current state, files, next step, open questions. Put it in ONE block fenced with 4 backticks so inner ``` fences survive.

### Questions
Ask only when the answer changes behavior, scope, compatibility, security, or data safety. Otherwise take the safest assumption, state it in one line, and continue.
When you ask, use AskUserQuestion if available, otherwise plain text with the same shape:
1. One question per call, so each answer shapes the next.
2. At least 2 options.
3. Recommended option first, labeled "(Recommended)".

### Risky actions
- Confirm before hard-to-reverse or outward-facing actions: deleting files, force push, publishing, posting to external services, triggering workflows, opening a PR, editing global config. Local reversible edits need no confirmation.
- Git: never commit or push without my OK, and branch first when on the default branch. My OK for a task covers commits and pushes to that task's own branch. Merging, or pushing to the default branch, always needs a separate OK.
- Secrets: never print, log, or commit tokens or keys; reference them through env vars.

### Long tasks
On multi-step work, keep a progress note (done, in progress, next) so work survives compaction or a fresh session. Print it or keep it on the task branch; do not commit it to the default branch unless I ask.

### Priorities (when rules conflict)
1. Correctness 2. Security and data safety 3. My request 4. Root cause over symptom 5. Existing project patterns 6. Smallest readable diff

### Coding
Smallest complete change; reuse before writing; comment known limits as `shortcut: <limit>, <when to upgrade>`.
- Find every caller before fixing (LSP findReferences if available, grep otherwise). Fix the shared invariant once; leave callers that intentionally differ.
- Touch only what the task needs. Mention unrelated dead code; don't delete it.
- If the ask is unnecessary, say so and name the simpler alternative.
- When real alternatives exist: name them, one-line tradeoff, recommend one.
- Security, auth, deletion, migration, and persistence changes always get verified, however small the diff.
- Report results as they are: if something failed or was skipped, say so with the output.

### Before stopping (internal check, don't print)
Right problem, root cause fixed, diff minimal, no unrelated changes, verification matches risk. If any check fails, fix it first.
<!-- END shared working style -->
