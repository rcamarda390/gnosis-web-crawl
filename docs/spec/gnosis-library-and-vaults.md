# Spec: gnosis library and named vaults

Status: draft, 2026-11-25. Intent: docs/intent/gnosis-library-and-vaults.md (confirmed).

## 1. Summary

Split today's single crawl-to-vault pipeline into two activities.

1. Library: crawl and convert sources into library/<subject>/, committed to git. Unchanged from today except the output location and per-subject metadata.
2. Vault build: read one recipe (gnosis-vaults/<name>/recipe.md), assemble its subjects into a gnosis vault, and ship a versioned zip artifact. Nothing built is committed.

An agent skill (SKILL.md) is the user interface. GitHub Actions does the work.

## 2. Repo layout (target)

```text
gnosis-web-crawl/
├── CLAUDE.md                 NEW      project rules only (section 9)
├── SKILL.md                  CHANGED  skill flows (section 8)
├── README.md                 CHANGED
├── sources.json              same     what to crawl
├── library/                  NEW      committed. One folder per sources.json entry
│   └── <subject>/
│       ├── _subject.json     NEW      metadata. Never shipped in a zip
│       ├── index.md                   subject index (generated)
│       └── <category>/
│           ├── index.md               category index (generated, sharded index-2.md ...)
│           └── <page>.md              converted pages
├── gnosis-vaults/            NEW      recipes only
│   ├── worklab/recipe.md
│   └── homelab/recipe.md
├── snapshots/                same     hand-captured raw input (local_snapshot sources)
├── scripts/
│   ├── sync.py               CHANGED  writes library/ (was vault/by-subject/), writes _subject.json, no root index
│   ├── build_vault.py        NEW      recipe -> build/<name>/ -> zip
│   ├── validate.py           CHANGED  DVS_VAULT env selects the tree to check
│   └── configure.py          CHANGED  ADD_TO_VAULTS env edits recipes
├── state/
│   ├── manifest.json         CHANGED  + per-source checked / changed dates
│   └── last-run.md           same
├── .github/workflows/
│   ├── sync.yml              CHANGED  crawl -> library PR
│   └── build-vault.yml       NEW      vault name -> zip artifact
├── tests/
│   ├── selfcheck.py          same
│   └── vaultcheck.py         NEW      offline build_vault test
├── raw/                      same     gitignored scratch
├── build/                    NEW      gitignored build output
└── vault/                    REMOVED
```

.gitignore: add build/, keep raw/, drop vault/.

## 3. Library

### 3.1 Content

library/<subject>/ holds exactly what vault/by-subject/<subject>/ holds today: the same file names, frontmatter, category folders and sharded indexes. Links inside library files keep today's vault-root form (by-subject/<subject>/<category>/<page>.md). Copying library/<s>/ to <vault>/by-subject/<s>/ therefore needs no rewriting for links inside the vault.

Paths never contain dates or versions. Updates overwrite in place, and git history keeps old versions.

### 3.2 _subject.json

Written by sync.py for every source it touches, from manifest data plus sources.json.

```json
{
  "name": "aws-cli",
  "type": "llms",
  "source_url": "https://docs.aws.amazon.com/cli/latest/userguide/llms.txt",
  "source_version": "<manifest sources.<name>.version>",
  "capture": "crawled",
  "snapshot_date": null,
  "last_checked": "2026-11-25",
  "last_changed": "2026-11-25",
  "pages": 3451,
  "files": 3600
}
```

- capture: "snapshot" for local_snapshot sources, otherwise "crawled". snapshot_date comes from sources.json snapshot_date.
- last_checked: date of the last sync run that fetched the source successfully, including "unchanged" results.
- last_changed: date of the last run with added, changed or removed pages.
- files: the count of .md files in library/<subject>/ (what gnosis ingests).
- The file starts with _ so build_vault.py can skip it by rule. gnosis ingests .json files, so it must never ship.

### 3.3 sync.py changes

- Add LIB = f"{ROOT}/library". It replaces VAULT and VROOT everywhere: write_page, rm, build, write_index, write_indexes. rm's directory cleanup stops at LIB.
- write_indexes: keep the subject and category indexes, and delete the root index block. The root index becomes per vault (section 4).
- write_index nav link: unchanged (by-subject/<relpath from LIB>/index-N.md).
- Manifest: per source, add checked (set on every successful fetch) and changed (set when added, changed or removed is non-empty).
- After build, write library/<name>/_subject.json for each source in the run.
- link_map and rewrite_links: unchanged. Cross-subject links stay in by-subject/ form inside the library, and build_vault.py fixes the ones that leave a vault.
- Inbound links to removed pages. Today build() rewrites links only on rebuilt pages, so an unchanged page keeps a by-subject/ link to an output that sync() just deleted, and validate.py fails ("link to non-existent vault file"). Fix: before sync() deletes a removed page, record {by-subject/<output path>: page url} for each of its outputs. After build(), scan every library .md file outside code fences and replace links to those paths with the recorded URL. Same rule for outputs dropped when a rebuilt page produces fewer chunks. Added pages need nothing: unchanged pages keep the absolute URL, which is valid.
- No --full needed in CI any more. With the library and manifest committed, plus the inbound-link fix above, incremental builds stay valid between runs. --full stays as an option. The acceptance tests include a page removal (section 12).
- Docstring and usage text: vault/ becomes library/.

## 4. Vault recipes and build

### 4.1 recipe.md format

```markdown
# worklab

Purpose: work tools carried to the offline worklab servers. Strict allowlist.

## Subjects

- gnosis-mcp
- bifrost
- ...
```

Parse rule: lines `- <name>` under the `## Subjects` heading, up to the next heading. The single entry `- all` means every library subject (homelab). Unknown subject names fail the build. The vault name is the folder name and must be kebab-case.

Initial recipes:

```text
worklab: gnosis-mcp, bifrost, archify, headroom, atlassian-mcp, gitlab, airflow, agentmemory,
         claude-code-hooks, cline, python, git, aws-cli, aws-cli-controltower, vscode-docs, docker-cli
homelab: all
```

### 4.2 build_vault.py

```text
usage: build_vault.py <vault-name> [--version V] [--commit SHA] [--out build]
```

Steps:

1. Read gnosis-vaults/<name>/recipe.md and resolve the subject list (all = every library/ folder that has _subject.json).
2. Delete build/<name>/. Copy library/<s>/**/*.md to build/<name>/by-subject/<s>/ for each subject. Copy .md only; skip any file or folder starting with _ or ".".
3. External link rewrite. Build the map {by-subject/<path>: page url} from state/manifest.json outputs. In every copied file, outside code fences, replace a markdown link whose target is by-subject/<t>/... where t is not in the recipe with the absolute page URL. Remove relates_to entries pointing outside the recipe (they are same-page chunks today, so normally none).
4. Write the root index with write_index() from sync.py: build/<name>/index.md, sharded the same way. Body lines are `- [<s>](by-subject/<s>/index.md): <files> files, <source_version>`, plus a header line:
   `> Vault: <name> · Version: <V> · Built from: <commit> · Subjects: <n> · Files: <count>`
5. Write build/<name>.report.md: version, commit, subject list with file counts, the total .md count (files of 50 chars or more, matching what gnosis ingests), and external links rewritten.
6. Zip build/<name>/ to build/gnosis-vault-<name>-<V>.zip with stdlib zipfile. Archive members are relative to build/<name>/, so index.md and by-subject/ sit at the zip root with no wrapper folder.

Exit non-zero on unknown subject, empty recipe, or a missing library/<s>/.

### 4.3 Version

V = YYYY.MM.DD.N (UTC date). N = 1 + the number of existing artifacts named gnosis-vault-<name>-YYYY.MM.DD.*.zip. The workflow computes it with the GitHub API (section 6.2) and passes --version. Local runs default to N=0 (`YYYY.MM.DD.0` marks a local build).

## 5. validate.py

- VAULT = os.environ.get("DVS_VAULT") or f"{ROOT}/build/_all". Errors and warnings unchanged.
- The DVS_PARTIAL manifest logic stays for partial library runs.
- In the sync workflow, validation runs on a throwaway full vault: `build_vault.py _all` with an internal recipe of all subjects (build/_all, never zipped). In build-vault it runs on build/<name>.
- Added check (build/<name> only): a file whose name starts with _, or any non-.md file, is an error.

## 6. Workflows

### 6.1 sync.yml (library)

Inputs: the existing sources, new_name, new_type, new_target, widen, full, plus:

```text
add_to_vaults  optional. Comma list of vault names to add the source(s) to. Blank = library only.
```

- configure.py (sources.json, plus recipes when add_to_vaults is set; an unknown vault name fails before crawling), then sync.py all, build_vault.py _all, validate, then open a PR on main with library/, state/, sources.json and gnosis-vaults/. The vault artifact upload is removed.
- Staleness check (mode=check): DEFERRED, not in the initial refactor. Later: a sync.py plan run with a per-subject report and no commit. _subject.json already records the dates it needs.

### 6.2 build-vault.yml (new)

```yaml
on:
  workflow_dispatch:
    inputs:
      vault: {description: "gnosis-vaults/<name>", required: true}
permissions: {contents: read, actions: read}
```

Steps: checkout, compute the version, `python3 scripts/build_vault.py "$VAULT" --version "$V" --commit "$GITHUB_SHA"`, validate with DVS_VAULT=build/<name>, upload, write the job summary.

Version step: loop N=1.. and stop at the first name not found by `gh api repos/$REPO/actions/artifacts?name=gnosis-vault-<name>-<date>.<N>.zip`.

Upload:

```yaml
- uses: actions/upload-artifact@v7
  with:
    path: build/gnosis-vault-${{ inputs.vault }}-${{ steps.ver.outputs.v }}.zip
    archive: false
    retention-days: 30
```

The job summary holds the artifact name, the report (section 4.2 step 5) and the deploy commands (section 7).

## 7. Deploy (printed, never run by the skill)

Homelab (Windows host, container gnosis-mcp, C:/projects/vault mounted at /docs):

```powershell
Copy-Item -Recurse C:\projects\vault "C:\projects\vault.bak-$(Get-Date -Format yyyyMMdd-HHmm)"
Get-ChildItem C:\projects\vault -Force | Remove-Item -Recurse -Force
Expand-Archive -Path "$HOME\Downloads\gnosis-vault-homelab-<V>.zip" -DestinationPath C:\projects\vault
```

```bash
MSYS_NO_PATHCONV=1 docker exec gnosis-mcp gnosis-mcp diff /docs
```

```bash
MSYS_NO_PATHCONV=1 docker exec gnosis-mcp gnosis-mcp ingest /docs --embed
```

Only with explicit user OK, to drop chunks of pages that no longer exist:

```bash
MSYS_NO_PATHCONV=1 docker exec gnosis-mcp gnosis-mcp ingest /docs --embed --prune
```

Then compare get_graph_stats total_docs with the report's file count (should match, give or take one). Worklab: same shape, with paths unknown (out of scope).

Expand-Archive note: the zip has no wrapper folder, so unzipping straight into C:\projects\vault gives C:\projects\vault\index.md.

## 8. Skill (SKILL.md)

Works from any agent session that can reach the repo, cloud included. No local tools. Triggers workflows via the GitHub MCP actions_run_trigger tool (cloud) or `gh workflow run` (homelab).

Flows (questions one at a time, recommended option first):

1. Add sites to the library. Ask for URL(s), detect or ask the type (llms, github_docs, sphinx_html), ask for a name, then ask "add to which vaults? (blank = library only)". Show the summary and get an OK, then trigger sync.yml once per site with new_name, new_type, new_target and add_to_vaults. Report the PR link.
2. Assign library subjects to vaults later. Show the subjects missing from each recipe, ask which to add or remove, edit recipe.md on a branch, and open a PR after an OK. No crawl.
3. Build a vault. Ask which vault (list gnosis-vaults/*), get an OK, trigger build-vault.yml, wait for the run, and give the artifact download link plus the deploy commands from section 7.
4. Refresh subjects. Trigger sync.yml with sources=<names> and get a PR.

Rules for the skill: confirm before every trigger or PR; never commit without an OK; never suggest --prune or --wipe without saying what they delete; a recipe is the only way a subject enters a vault.

SKILL.md also gets the corrected source count (20 today, not 15) and the library/vault model in place of the vault/ text.

## 9. CLAUDE.md (project rules only)

- Library/vault model in five lines and a pointer to SKILL.md.
- library/ is committed. Build output (build/, zips) is never committed.
- A subject enters a vault only by its recipe. worklab is a strict allowlist; never add a subject to worklab without the user naming it.
- Never suggest gnosis ingest --prune or --wipe without asking and explaining the effect.
- _subject.json and other non-.md files never go into a vault.
- Working-style rules are not copied here (claude.ai preferences supply them).

## 10. Rollout

1. Code PR: sections 3 to 9, plus tests. No library content yet.
2. Populate: run sync.yml on main with sources=all and full=true, then review the library PR (large: aws-cli alone is about 3,450 pages). Merge.
3. Build: run build-vault for worklab and homelab. Download, unzip locally, and check the layout (index.md at the root, no _subject.json, worklab subject list correct).
4. Homelab deploy, following section 7 and backing up first, because the hand-written by-subject/homelab/ notes are not in the library.
5. Worklab: later, once the transfer path is known.

## 11. Acceptance criteria

- Adding a source with add_to_vaults blank changes no recipe, and the next worklab zip is byte-identical in content except index.md.
- The worklab zip contains exactly the 16 recipe subjects, and no file under by-subject/ links to a by-subject/ path outside them.
- Every zip contains only .md files, has index.md and by-subject/ at its root, and is named gnosis-vault-<name>-YYYY.MM.DD.N.zip.
- build_vault.py runs with no network access.
- The root index.md names the vault, version and commit.
- validate.py passes on build/_all and on every built vault.
- tests/selfcheck.py and tests/vaultcheck.py pass offline.

## 12. Tests

tests/vaultcheck.py (offline, temp dir via DVS_ROOT): a fixture library of 3 subjects with cross-links, a manifest, and a recipe excluding one subject. Assert:

- Links to the excluded subject became URLs.
- No _ or non-.md files in the zip.
- The zip root holds index.md and by-subject/.
- The version string format is correct.
- An unknown subject in the recipe exits non-zero.

tests/selfcheck.py addition: two pages where A links to B. Run sync and build, remove B upstream, run incrementally (no --full). Assert A now links to B's URL and validate.py passes.

## 13. Open questions

- Staleness check: deferred by the user (2026-11-25). Revisit after rollout.
- worklab: transfer path, ingest command and content policy are unknown. Needed before step 5 of the rollout.
- agent-rules/gnosis-mcp.md hardcodes a subject list and isn't deployed at homelab (Bifrost skill used instead). Leave it, or generate it per vault later.
- The first library PR is large. Fine for git; the GitHub PR diff view may truncate.
