---
name: doc-vault-sync
description: Crawl docs sites, GitHub repos, PyPI READMEs into a committed markdown library, then build named gnosis-mcp vaults (worklab, homelab, ...) from recipes as versioned zip artifacts. Use when asked to add or re-crawl a site, add a library subject to a vault, build or deploy a gnosis vault, or check the doc library.
---

# doc-vault-sync

Repo: rcamarda390/gnosis-web-crawl (private). Stdlib python only. Spec: docs/spec/gnosis-library-and-vaults.md.

Two activities:

```
crawl  sources.json -> library/<subject>/ (committed, one folder per source)        workflow docs-sync, PR
build  gnosis-vaults/<vault>/recipe.md + library/ -> gnosis-vault-<vault>-<V>.zip  workflow build-vault, artifact 30 days
```

A recipe is the only way a subject enters a vault. worklab = strict allowlist. homelab = "- all".

## Agent flows

Ask one question at a time, recommended option first, plus room for a typed answer. Confirm before every workflow trigger or PR. Never commit without the user's OK. Works from a cloud session: no local tools needed. Trigger workflows with the GitHub MCP actions_run_trigger tool (cloud) or gh workflow run (homelab).

1. Add sites to the library. Ask for URL(s). Pick or ask the type (llms if the site serves /llms.txt, github_docs for a repo, sphinx_html for explicit page URLs). Ask a kebab-case name. Ask "add to which vaults? blank = library only, decide later" (list gnosis-vaults/*; never suggest worklab unless the user names it). Show the summary, get an OK, then trigger docs-sync on main once per site: new_name, new_type, new_target, add_to_vaults. Report the PR link. Hand-captured sites (Firecrawl) go into snapshots/<name>/ by PR, with a local_snapshot entry in sources.json.
2. Assign library subjects to vaults later. Show subjects in library/ that each recipe lacks. Ask which to add or remove. Edit gnosis-vaults/<vault>/recipe.md (lines "- <subject>" under "## Subjects") on a branch, and open a PR after an OK. No crawl.
3. Build a vault. Ask which vault (list gnosis-vaults/*). Get an OK. Trigger build-vault with vault=<name>. To ship only newly added subjects (fast ingest), also set only=<subject,...>: the zip becomes gnosis-vault-<name>-<V>-delta.zip with just those subjects + root index, at full-vault paths. When the run finishes, give the artifact download link from the run summary (artifact gnosis-vault-<name>-YYYY.MM.DD.N.zip) and the deploy steps below.
4. Refresh subjects. Trigger docs-sync with sources=<names> (or all). Report the PR.
5. New vault. Create gnosis-vaults/<name>/recipe.md (# <name>, Purpose line, ## Subjects list) by PR after an OK.

## Deploy a vault (print for the user, never run)

Homelab: container gnosis-mcp, C:/projects/vault mounted at /docs. The zip has index.md and by-subject/ at its root.

```powershell
Copy-Item -Recurse C:\projects\vault "C:\projects\vault.bak-$(Get-Date -Format yyyyMMdd-HHmm)"
Get-ChildItem C:\projects\vault -Force | Remove-Item -Recurse -Force
Expand-Archive -Path "$HOME\Downloads\gnosis-vault-<vault>-<V>.zip" -DestinationPath C:\projects\vault
```

```bash
MSYS_NO_PATHCONV=1 docker exec gnosis-mcp gnosis-mcp diff /docs
```

```bash
MSYS_NO_PATHCONV=1 docker exec gnosis-mcp gnosis-mcp ingest /docs --embed
```

Delta zip (build-vault only=...): unzip into an empty staging folder and over the vault folder, then ingest only the staging folder (homelab: docker cp it to /tmp/vault-delta in the container). Paths match the full vault, so keys match and later full ingests skip them by hash. Never --prune or --wipe a delta root: it holds only the delta.

Worklab delta (zip on the Windows bastion, which reaches the worklab host; log in as adm_racamarda, sudo for file copies and docker; vault folder /usr/local/hrsc/gnosis-mcp/docs, mounted as /docs in the gnosis-mcp container). Replace <V> and <worklab-host>.

Bastion (PowerShell): hash, then copy to the worklab host

```powershell
$zip = "$HOME\Downloads\gnosis-vault-worklab-<V>-delta.zip"
Get-FileHash $zip -Algorithm SHA256
scp $zip adm_racamarda@<worklab-host>:/tmp/
```

Worklab host (bash): unzip into an empty staging folder (no unzip: python3 -m zipfile -e <zip> /tmp/vault-delta), check it is .md only, copy over the vault folder

```bash
rm -rf /tmp/vault-delta && mkdir -p /tmp/vault-delta && cd /tmp/vault-delta && unzip -q /tmp/gnosis-vault-worklab-<V>-delta.zip
```

```bash
find /tmp/vault-delta -type f | wc -l; find /tmp/vault-delta -type f ! -name '*.md' | head; ls /tmp/vault-delta/by-subject
```

```bash
sudo cp -r /tmp/vault-delta/. /usr/local/hrsc/gnosis-mcp/docs/
```

Ingest only the delta, then clean up

```bash
sudo docker exec -u root gnosis-mcp rm -rf /tmp/vault-delta && sudo docker cp /tmp/vault-delta gnosis-mcp:/tmp/vault-delta
```

```bash
sudo docker exec gnosis-mcp gnosis-mcp diff /tmp/vault-delta
```

```bash
sudo docker exec gnosis-mcp gnosis-mcp ingest /tmp/vault-delta --embed
```

```bash
sudo docker exec -u root gnosis-mcp rm -rf /tmp/vault-delta; rm -rf /tmp/vault-delta /tmp/gnosis-vault-worklab-<V>-delta.zip
```

docker cp leaves root-owned files and docker exec runs as the container's non-root user, so the container rm needs -u root. The delta's root index.md is the full-vault index (every recipe subject), so copying it over the vault folder is correct. File count = build report delta count; get_graph_stats total_docs rises by about that. diff on the delta root may list the other documents as absent: expected, only --prune would act on it. --embed needs the embedding model offline on worklab; without it, drop --embed (keyword search only).

--prune (drops DB documents whose file is not under /docs) and --wipe (empties the whole DB) only with the user's explicit OK. After ingest, get_graph_stats total_docs should match the build report's ingested count, give or take one. Back up hand-written files in C:/projects/vault (for example by-subject/homelab/) before emptying it: they are not in the library.

## Sources (22 entries)

```
gnosis-mcp      github_docs  nicholasglazer/gnosis-mcp  all markdown: README, CHANGELOG, CLAUDE, CONTRIBUTING, SECURITY, CODE_OF_CONDUCT, llms-install, docs/, agents/, skills/ (gnosismcp.com/doc/docs renders the same docs/ files, has no .md endpoint, and its version lags, so the site is not crawled)
bifrost         llms         docs.getbifrost.ai/llms.txt (+ /_llms/oss.md), api-reference and changelogs excluded. extra_pages: 16 pages linked inside the docs but absent from llms.txt (found by a follow_links scan 2026-12-16)
bifrost-changelogs llms      docs.getbifrost.ai/_llms/changelogs.txt: Open Source v2.x stable releases only (include ^/changelogs/v2.X.Y; no prereleases, v1, Enterprise, Edge, CLI, Helm)
bifrost-api     openapi      docs.getbifrost.ai/openapi/openapi-oss.json (OSS spec, not openapi.json): one page per tag + overview (auth schemes, error schemas)
archify         github_docs  tt-a1i/archify  README.md, docs/
headroom        github_docs  headroomlabs-ai/headroom  README.md, docs/ (repo docs/content/docs already holds the docs.headroomlabs.ai pages; site has no .md endpoint, every fetch 404)
atlassian-mcp   llms         mcp-atlassian.soomiles.com/llms.txt
gitlab          llms         docs.gitlab.com latest: /user, /ci, /releases/19
airflow         sphinx_html  stable index.html, best-practices.html
agentmemory     github_docs  rohitg00/agentmemory  README.md, docs/
agentmemory-site llms        www.agent-memory.dev/docs/llms.txt + follow_links: whole site at every depth (docs, /agents, /vs, /research ...). .md pages captured as served; HTML-only pages converted (html_pages: Firecrawl, then TinyFish). Seeds: llms.txt + extra_pages (site root and section roots, whose links Firecrawl trims). max_pages 400. Different pages from the repo's docs/
claude-code-hooks llms       code.claude.com/docs/llms.txt: hooks.md, hooks-guide.md only
cline           llms         docs.cline.bot/llms.txt: Configurations pages (tools, rules, skills, plugins, MCP, hooks, scheduling, connectors, clineignore) plus /sdk/plugins
aws-cli         llms         docs.aws.amazon.com/cli/latest/userguide/llms.txt (.md endpoints), full.md and document-history.md excluded
aws-cli-controltower sphinx_html reference/controltower command pages (29 pages: index + 28 commands)
python          sphinx_html  docs.python.org/3 tutorial, cmdline, reference index, 30 stdlib pages (body ends at div.clearer, no pager)
git             sphinx_html  git-scm.com/docs 30 command and concept pages (body_re: div#main up to footer)
docker-cli      local_snapshot docs.docker.com/reference/cli/docker  snapshots/docker-cli/: 57 pages (container, image, network, volume, system command groups and their parent pages), Firecrawl-scraped 2026-10-19. Site unreachable from CI. Not converted: system events, compose, buildx, builder, context, mcp, model, scout, desktop, dhi, pass, offload, swarm, plugin and other groups
vscode-docs     llms         code.visualstudio.com/llms.txt
codeburn        local_snapshot codeburn.app/docs  snapshots/codeburn/ (2026-10-12)
codeburn-repo   github_docs  getagentseal/codeburn  README, CHANGELOG, CONTRIBUTING, SECURITY, SUPPORT, CODE_OF_CONDUCT, docs/
codeburn-site   local_snapshot codeburn.app non-docs pages  snapshots/codeburn-site/ (2026-10-12)
pine-script-docs local_snapshot tradingview.com/pine-script-docs  snapshots/pine-script-docs/: Pine Script v6 user manual (2026-10-26)
terraform-cli   local_snapshot developer.hashicorp.com/terraform/cli/v1.9.x/commands  snapshots/terraform-cli/: 43 pages, the full v1.9.x command reference (matches Terraform 1.9.8). TinyFish-fetched 2026-12-10; env, workspace list, workspace show re-scraped with Firecrawl. developer.hashicorp.com was not reachable directly from the cloud session. Excluded: terraform stacks (needs 1.10+), query, state identities, metadata (not in 1.9)
kubectl         local_snapshot v1-35.docs.kubernetes.io/docs/reference/kubectl/generated  snapshots/kubectl/: 112 pages, the full kubectl v1.35 command reference (index, kubectl, 110 commands and subcommands). TinyFish-fetched 2026-12-10, spot-checked against Firecrawl; version banner and page footer removed, two-row flag tables folded to one row per flag
```

Fetch env for llms sources (sync.py): DVS_FETCHER=tinyfish routes fetches through TinyFish (proxy adds the key). FIRECRAWL_API_KEY (any value where the proxy injects the real key) turns on Firecrawl: it converts HTML-only pages (html_pages) and, under TinyFish, re-fetches .md pages raw (TinyFish can HTML-escape them). FIRECRAWL_RPM paces Firecrawl (default 10, the plan limit; a full agentmemory-site crawl takes about 30 minutes). DVS_PROGRESS=1 prints one line per page.

## Loading into gnosis (verified in gnosis-mcp 0.17.5 source and a real ingest, 2026-11-25)

gnosis-mcp ingest walks the root at any depth for .md .txt .ipynb .toml .csv .json (plus .rst/.pdf when installed). Document identity = path relative to the ingest root, so the zip has no wrapper folder. Nothing is skipped by name: a vault ships .md files only (build_vault.py copies .md only, validate.py errors on anything else). Files under 50 chars are skipped. Unchanged content hash = skipped, so a new vault version re-ingests only changed files. Link targets are stored verbatim: links are vault-root paths (by-subject/...) or absolute URLs.

## Layout

```
sources.json            what to crawl
library/<subject>/      committed converted markdown + _subject.json (source_url, source_version, capture, snapshot_date, last_checked, last_changed, pages, files). Links use the vault-root form by-subject/<subject>/...
gnosis-vaults/<vault>/  recipe.md only (purpose + ## Subjects list, or "- all")
scripts/sync.py         plan | sync | build | all  -> library/
scripts/build_vault.py  <vault> [--version V] [--commit SHA] -> build/<vault>/, build/<vault>.report.md, build/gnosis-vault-<vault>-<V>.zip. "_all" = every subject, validation only, no zip
scripts/validate.py     gnosis checks on DVS_VAULT (default build/_all). Must pass before merge
scripts/configure.py    workflow inputs -> sources.json and recipe edits (new site, widen, add_to_vaults)
state/manifest.json     per page sha256, source version, output files; per source checked/changed dates
state/last-run.md       crawl report, becomes the PR body
snapshots/<name>/       committed hand-captured markdown for local_snapshot sources. One file per page, slug "--" = "/", "index" = base_url
raw/                    GITIGNORED scratch, regenerated
build/                  GITIGNORED vault builds
tests/selfcheck.py      offline: change detection, removed-page links, refill
tests/vaultcheck.py     offline: build_vault, zip layout, recipe edits
```

## Commands

```bash
python3 scripts/sync.py plan
python3 scripts/sync.py all --source gitlab
python3 scripts/build_vault.py _all && python3 scripts/validate.py
python3 scripts/build_vault.py worklab
python3 scripts/build_vault.py worklab --only terraform-cli   # delta zip: that subject + root index
python3 tests/selfcheck.py && python3 tests/vaultcheck.py
GNOSIS_MCP_DATABASE_URL=/tmp/test.db python3 tests/golden.py   # after ingesting a built vault into that DB
```

## Workflows (manual only, Actions, Run workflow)

docs-sync (crawl into the library). Run on main: it opens a PR with library/, state/, sources.json and recipe changes. Branch runs only crawl and validate. Inputs:

```
sources        existing names, comma separated, or "all". Required unless new_name is set
new_name       crawl a NEW site (kebab-case). Needs new_type and new_target
new_type       llms | github_docs | sphinx_html
new_target     llms: index URL. github_docs: repo URL. sphinx_html: space-separated page URLs
widen          crawl DEEPER into the one source in sources. Space-separated: page URLs (llms, sphinx_html), repo path prefixes (github_docs), ^regex (llms that already has include)
add_to_vaults  add the new or named source(s) to these recipes, comma separated. Blank = library only. Unknown vault fails before crawling
full           refetch and rebuild every page of the selected sources
```

Builds are incremental: the library and manifest are committed, so only new or changed pages are rebuilt. A source whose library folder is missing is rebuilt automatically. Links from unchanged pages to removed pages are pointed at the source URL. Validation builds every subject as one vault (build/_all) and checks that every recipe still builds (a failing recipe warns).

build-vault (one vault -> zip). Input vault = folder name under gnosis-vaults/. Optional only = comma-separated recipe subjects for a -delta zip (same version counter). Version YYYY.MM.DD.N (UTC date, N = 1 + that day's earlier builds of the vault). Uploads the zip file itself (archive: false, so the download is not a zip inside a zip), kept 30 days. The run summary holds the download link, the build report and the deploy steps.

Links between crawled pages are rewritten at build to vault-root paths (gnosis keys links on the stored path); links to pages not in the library become absolute URLs, and build_vault.py turns links into subjects outside the vault into URLs. Index files shard into index.md, index-2.md, ... under 4 KB. relates_to is a YAML list of vault-root paths.

Build cleanup in sync.py, outside code fences only: strip_boilerplate() drops in-page TOC lists and headings, Mintlify footer, horizontal rules, hugo shortcodes, JSX wrapper tags (callout text, Note/Warning labels and tab or accordion titles are kept), badge and image-only lines; plain() removes bold and inline backticks. Whole-line patterns only, inline HTML survives. History blocks are kept: they carry version notes.

## Change detection

```
llms         sha256 of each cleaned page vs manifest
openapi      sha256 of each rendered tag page vs manifest
github_docs  git ls-remote HEAD sha vs manifest. Same sha = skip clone.
pypi_readme  sha256 of README + package version
```

## Rules

- Never stamp a version the source did not give. verified_against comes from source.
- gitlab entry is docs.gitlab.com latest, NOT 18.11.11-ee. Label says so. Do not relabel.
- Fetch failure never deletes a page. Index returning empty aborts that source.
- More than 50 percent of pages vanishing blocks removal.
- Output path derives from URL or repo path, never title. Updates overwrite. No dates or versions in paths.
- library/ is committed; build/ and zips never are. A vault ships .md files only.
- No frontmatter in raw/. Frontmatter added at build.
- Do not invent facts. Unknown = write "Needs verification".

## Add a source

Agent flow 1, or workflow inputs new_name, new_type, new_target (+ add_to_vaults). By hand: add an entry to sources.json. Types: llms, github_docs, pypi_readme, sphinx_html (explicit pages list, HTML body to markdown), local_snapshot (snapshots/<name>/), openapi (spec: OpenAPI 3.x JSON URL; one page per tag, H2 per operation, $ref resolved to depth 4, error bodies expanded once on the overview page). Run plan, then all, then build _all and validate.

## Needs verification

- GitLab 18.11.11-ee docs source (git tag v18.11.11-ee or instance /help).
- Airflow sphinx_html adapter: ran live (2 pages). verified_against says Needs verification because the stable page title carried no version. Code blocks carry no language tag.
- aws-cli built 2026-10-08 (3,451 files, manifest). New sources python, git, and 20 added airflow pages: untested live (sandbox egress blocked). Run Actions plan, then check errors list. aws-cli-controltower verified_against stays Needs verification. Python and git verified_against stays Needs verification unless title carries a version.
- Mintlify .md output stable across fetches (second real run will show).
- last_reviewed = date page last rebuilt, not date last checked.

Verified by Actions plan run 37479771971 (2026-10-06): bifrost sub-index /_llms/oss.md uses llms.txt link syntax (299 pages), atlassian-mcp 27 pages, gitlab 205 pages with .md fetch, no errors.
