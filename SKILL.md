---
name: doc-vault-sync
description: Crawl docs sites, GitHub repos, PyPI READMEs into a gnosis-mcp markdown vault. Detect which source pages changed since last run and rebuild only those. Use when asked to update, re-crawl, add, or check the doc vault.
---

# doc-vault-sync

Repo: rcamarda390/gnosis-web-crawl (private). Stdlib python only. No Firecrawl needed.

## Sources (10 subjects, 10 entries)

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
```

## Loading into gnosis (verified in gnosis-mcp 0.17.5 source)

```
gnosis-mcp ingest ./vault/ --prune
```

Keep the full vault/ tree on the host. Ingest is incremental: unchanged files (same content hash) are skipped, new and changed files are added or replaced, nothing is removed. Pages dropped from a source are deleted from vault/ by sync, so ingest needs --prune to remove their chunks from the DB. Preview with gnosis-mcp diff ./vault/ and gnosis-mcp prune ./vault/ --dry-run. Path is the document identity, so renames leave stale chunks until pruned.

## Versions

Every source has a version. sources.json "version" is required (no version, no run). Versions are additive: name@version is its own manifest key, raw/<name>/<version>/ and vault/by-subject/<name>/<version>/. A new version never replaces another.

```
by-subject/<name>/<version>/<category>/<name>-<path>-<version-slug>.md
frontmatter: category: <name>, tags: ["<name>", "<name>-<version>"]
slug always ends in the version slug (2.10.5 -> 2-10-5), so same page at two versions never collides on wikilink stem
indexes: root -> by-subject/<name>/index.md (lists versions) -> <version>/index.md -> <category>/index.md
```

Real version known: set "version": "2.10.5" and use {version} in URLs and version_label (see airflow entry, disabled until Rob names versions). Source gives no version: "unpinned" (label stays "snapshot <date>", verified_against says what the source gave). Never invent one.

```bash
python3 scripts/sync.py all --full --source airflow --version 2.10.5   # runs even while the entry is disabled
```

## Layout

```
sources.json          what to crawl (edit this to add or scope a source)
scripts/sync.py       plan | sync | build | all
scripts/validate.py   gnosis checks, must pass before merge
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
2. Run all. Local runs rebuild only changed pages. Add --full to rebuild every page (CI always does).
3. Run validate. Must print "All checks passed." Errors: structure, fences, wikilinks, bold, file over 8192 chars (unless it holds one unsplittable block over 2000 chars). Warnings: file over 6500, H2 or code block over 2000, leftover inline backticks.
4. Weekly GitHub Action runs sync all --full, validate, uploads vault/ as artifact "vault" (90 days), and opens a PR only if state/ changed. The PR holds state/manifest.json and state/last-run.md: its diff is the change report.
5. Download the artifact, carry it to the gnosis host, ingest with --prune.

One source only: Actions, docs-sync, Run workflow, type the source name (for example gnosis-mcp). The artifact is named vault-<source> and holds that subject only. Ingest it WITHOUT --prune: a partial vault under --prune deletes every other subject from the DB. Locally: python3 scripts/sync.py all --full --source gnosis-mcp.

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

Add entry to sources.json. Types: llms, github_docs, pypi_readme, sphinx_html (explicit pages list, HTML body to markdown). Run plan, then all, then validate.

## Needs verification

- GitLab 18.11.11-ee docs source (git tag v18.11.11-ee or instance /help).
- Airflow sphinx_html adapter: ran live (2 pages). verified_against says Needs verification because the stable page title carried no version. Code blocks carry no language tag.
- Mintlify .md output stable across fetches (second real run will show).
- last_reviewed = date page last rebuilt, not date last checked.

Verified by Actions plan run 37479771971 (2026-10-06): bifrost sub-index /_llms/oss.md uses llms.txt link syntax (299 pages), atlassian-mcp 27 pages, gitlab 205 pages with .md fetch, no errors.
