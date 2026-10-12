---
name: doc-vault-sync
description: Crawl docs sites, GitHub repos, PyPI READMEs into a gnosis-mcp markdown vault. Detect which source pages changed since last run and rebuild only those. Use when asked to update, re-crawl, add, or check the doc vault.
---

# doc-vault-sync

Repo: rcamarda390/gnosis-web-crawl (private). Stdlib python only. Firecrawl is needed only to refresh the committed codeburn snapshots (see Refresh a snapshot source).

## Sources (16 subjects, 18 entries; vscode-docs is in sources.json, llms, code.visualstudio.com/llms.txt, and not described below)

```
gnosis-mcp      github_docs  nicholasglazer/gnosis-mcp  all markdown: README, CHANGELOG, CLAUDE, CONTRIBUTING, SECURITY, CODE_OF_CONDUCT, llms-install, docs/, agents/, skills/ (gnosismcp.com/doc/docs renders the same docs/ files, has no .md endpoint, and its version lags, so the site is not crawled)
bifrost         llms         docs.getbifrost.ai/llms.txt (+ /_llms/oss.md), api-reference and changelogs excluded
archify         github_docs  tt-a1i/archify  README.md, docs/
headroom        github_docs  headroomlabs-ai/headroom  README.md, docs/ (repo docs/content/docs already holds the docs.headroomlabs.ai pages; site has no .md endpoint, every fetch 404)
atlassian-mcp   llms         mcp-atlassian.soomiles.com/llms.txt
gitlab          llms         docs.gitlab.com latest: /user, /ci, /releases/19
airflow         sphinx_html  stable index.html, best-practices.html
agentmemory     github_docs  rohitg00/agentmemory  README.md, docs/
claude-code-hooks llms       code.claude.com/docs/llms.txt: hooks.md, hooks-guide.md only
cline           llms         docs.cline.bot/llms.txt: Configurations pages (tools, rules, skills, plugins, MCP, hooks, scheduling, connectors, clineignore) plus /sdk/plugins
aws-cli         llms         docs.aws.amazon.com/cli/latest/userguide/llms.txt (.md endpoints), full.md and document-history.md excluded
aws-cli-controltower sphinx_html reference/controltower command pages (29 pages: index + 28 commands)
python          sphinx_html  docs.python.org/3 tutorial, cmdline, reference index, 30 stdlib pages (body ends at div.clearer, no pager)
git             sphinx_html  git-scm.com/docs 30 command and concept pages (body_re: div#main up to footer)
codeburn        local_snapshot codeburn.app/docs, 40 pages, committed in snapshots/codeburn/ (site blocked from CI egress and the sandbox). Excludes /docs/sponsors, translated /<lang>/docs copies. Copied by agents from Firecrawl output, not re-verified page by page
codeburn-site   local_snapshot codeburn.app non-docs content: /blog (index + 4 posts), /compare, /compare/ccusage, /telemetry, /agent, 4 landing pages (ai-coding-cost-tracker, claude-code-cost-tracker, cursor-usage, codex-usage), 13 files in snapshots/codeburn-site/. Slug "--" = "/". Excludes /, /teams, /media, /sponsor, /changelog (repo CHANGELOG covers it)
codeburn-repo   github_docs  getagentseal/codeburn  README, CHANGELOG, CONTRIBUTING, SECURITY, SUPPORT, CODE_OF_CONDUCT, docs/ (80 files incl. docs/providers and docs/design). Different page set from the site: 32 site pages have no repo equivalent
```

## Loading into gnosis (verified in gnosis-mcp 0.17.5 source)

```
gnosis-mcp ingest ./vault/ --prune
```

Keep the full vault/ tree on the host. Ingest is incremental: unchanged files (same content hash) are skipped, new and changed files are added or replaced, nothing is removed. Pages dropped from a source are deleted from vault/ by sync, so ingest needs --prune to remove their chunks from the DB. Preview with gnosis-mcp diff ./vault/ and gnosis-mcp prune ./vault/ --dry-run. Path is the document identity, so renames leave stale chunks until pruned.

## Layout

```
sources.json          what to crawl (edit this to add or scope a source)
snapshots/<source>/   COMMITTED pre-scraped markdown for local_snapshot sources. <slug>.md, slug index = base_url, "--" in slug = "/"
scripts/sync.py       plan | sync | build | all
scripts/validate.py   gnosis checks, must pass before merge (DVS_PARTIAL=1 for partial vaults)
scripts/configure.py  workflow inputs -> sources.json edits (new site, widen)
state/manifest.json   per page sha256, source version, output files
state/last-run.md     human report, becomes PR body
raw/<source>/         cleaned source markdown. GITIGNORED, regenerated every run
vault/                gnosis input. GITIGNORED, shipped as the workflow artifact "vault". Run: gnosis-mcp ingest ./vault/ --prune
tests/selfcheck.py    offline test of change detection
```

## Commands

```bash
python3 scripts/sync.py plan
python3 scripts/sync.py all --source gitlab
python3 scripts/validate.py
python3 tests/selfcheck.py
GNOSIS_MCP_DATABASE_URL=/tmp/test.db python3 tests/golden.py   # after ingesting ./vault/ into that DB
```

## Replay loop

1. Run plan. Read added / changed / removed / errors.
2. Run all. Rebuilds only changed pages. Add --full to rebuild every page.
3. Run validate. Must print "All checks passed." Errors: structure, fences, wikilinks, bold, file over 8192 chars (unless it holds one unsplittable block over 2000 chars). Warnings: file over 6500, H2 or code block over 2000, leftover inline backticks.
4. Manual-only GitHub Action (cron removed 2026-10-07): configure, sync all, validate, upload artifact (90 days), open a PR if anything changed. The PR holds state/manifest.json, state/last-run.md and any sources.json change: its diff is the change report.
5. Download the artifact, carry it to the gnosis host, ingest with --prune.

Actions, docs-sync, Run workflow (manual only, no cron). Inputs:

```
sources     existing names, comma separated, or "all". Required unless new_name is set
new_name    crawl a NEW site (kebab-case). Needs new_type and new_target
new_type    llms | github_docs | sphinx_html
new_target  llms: index URL. github_docs: repo URL. sphinx_html: space-separated page URLs
widen       crawl DEEPER into the one source in sources. Space-separated: page URLs (llms, sphinx_html), repo path prefixes (github_docs), ^regex (llms that already has include)
full        rebuild every page of the selected sources. Default false: only new or changed pages are built
```

Refresh = sources only. Unchanged pages (same hash as state/manifest.json) are not rebuilt and not in the artifact. github_docs sources with the same HEAD sha are skipped outright. Run on main: the PR then carries state/manifest.json, state/last-run.md and any sources.json change from new_name or widen. Branch runs only upload the artifact and do not save the config change.

Artifact is vault (sources all) or vault-<names>. A selective artifact is PARTIAL: ingest it WITHOUT --prune (a partial vault under --prune deletes every other subject). Validate runs with DVS_PARTIAL=1 for selective runs: links to pages that are in the manifest but not in the artifact are accepted. For --prune: run sources=all, full=true, then ingest the whole vault. Locally: python3 scripts/sync.py all --full --source gnosis-mcp,git (comma list ok).

Links between crawled pages are rewritten at build to vault-root-relative paths (gnosis keys links on the stored path); links to pages not in the vault become absolute URLs. Index files shard into index.md, index-2.md, ... under 4 KB. relates_to is a YAML list of vault-root paths.

vault/ and raw/ are never committed. Build cleanup in sync.py, outside code fences only: strip_boilerplate() drops in-page TOC lists and headings, Mintlify footer, horizontal rules, hugo shortcodes, JSX wrapper tags (callout text, Note/Warning labels and tab or accordion titles are kept), badge and image-only lines; plain() removes bold and inline backticks. Whole-line patterns only, inline HTML survives. History blocks are kept: they carry version notes.

## Change detection

```
llms         sha256 of each cleaned page vs manifest
github_docs  git ls-remote HEAD sha vs manifest. Same sha = skip clone.
pypi_readme  sha256 of README + package version
```

## Rules

- Never stamp a version the source did not give. verified_against comes from source.
- gitlab entry is docs.gitlab.com latest, NOT 18.11.11-ee. Label says so. Do not relabel.
- Fetch failure never deletes a page. Index returning empty aborts that source.
- More than 50 percent of pages vanishing blocks removal.
- Output path derives from URL or repo path, never title. Updates overwrite.
- No frontmatter in raw/. Frontmatter added at build.
- Do not invent facts. Unknown = write "Needs verification".

## Add a source

Easiest: workflow inputs new_name, new_type, new_target (scripts/configure.py edits sources.json, PR saves it). By hand: add entry to sources.json. Types: llms, github_docs, pypi_readme, sphinx_html (explicit pages list, HTML body to markdown), local_snapshot (reads snapshots/<name>/*.md; needs base_url, version_label, snapshot_date; not available as workflow new_type). Run plan, then all, then validate.

## Refresh a snapshot source (codeburn, codeburn-site)

No live fetch: sync reads the committed files, so a refresh means re-scraping into snapshots/<name>/ first.

```
1. firecrawl_map https://codeburn.app  -> URL list
2. firecrawl_scrape each page, ONE at a time with a few seconds between calls (parallel scrapes hit the req/min limit), formats markdown, onlyMainContent true
3. write snapshots/<name>/<slug>.md verbatim: no frontmatter, drop nav, footer, CTA, sponsor and promo blocks
4. bump snapshot_date in sources.json
5. python3 scripts/sync.py all --full --source codeburn,codeburn-site,codeburn-repo
6. DVS_PARTIAL=1 python3 scripts/validate.py
```

codeburn-repo needs no scrape: github_docs, skipped when HEAD sha is unchanged.

## Needs verification

- codeburn and codeburn-site snapshots (53 pages) were copied by agents and not diffed against a re-scrape. Overlap with codeburn-repo content is expected (duplicate topics in search).

- GitLab 18.11.11-ee docs source (git tag v18.11.11-ee or instance /help).
- Airflow sphinx_html adapter: ran live (2 pages). verified_against says Needs verification because the stable page title carried no version. Code blocks carry no language tag.
- aws-cli built 2026-10-08 (3,451 files, manifest). New sources python, git, and 20 added airflow pages: untested live (sandbox egress blocked). Run Actions plan, then check errors list. aws-cli-controltower verified_against stays Needs verification. Python and git verified_against stays Needs verification unless title carries a version.
- Mintlify .md output stable across fetches (second real run will show).
- last_reviewed = date page last rebuilt, not date last checked.

Verified by Actions plan run 37479771971 (2026-10-06): bifrost sub-index /_llms/oss.md uses llms.txt link syntax (299 pages), atlassian-mcp 27 pages, gitlab 205 pages with .md fetch, no errors.
