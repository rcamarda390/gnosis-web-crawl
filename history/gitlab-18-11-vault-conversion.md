# GitLab 18.11.11-ee docs → gnosis-mcp vault (conversion log)

Source pages requested (5 URLs, all GitLab doc *section landing pages*):

- Release notes: `https://docs.gitlab.com/releases/18/gitlab-18-11-released/` — 1 page
- CI/CD (`topics/build_your_application/`) — a landing page whose actual content lives at
  `docs.gitlab.com/ci/`, mapped at ~200 pages
- Administer (`administration/`) — 377 pages (this count already includes everything under
  `administration/configure/`, since `configure/` is itself one node inside the `administration/`
  sitemap tree, not a separate 5th tree)
- Maintain (`administration/operations/`) — 9 pages (small; this is the "Maintain GitLab" section)
- Configure (`administration/configure/`) — subset of the 377 `administration/` pages above

**Real total: ~587 source pages**, not 5. A full crawl at that scale means thousands of Firecrawl
tool calls and many hours — not viable in one sitting. User chose to batch this across multiple
sessions rather than narrow scope or run it unattended in the background.

## Batch 1 (2026-09-02)

Converted: release notes (1 source page) + `administration/operations/` (9 source pages, the
"Maintain GitLab" landing page's real content: `gitlab-sshd`, `gitlab_sshd_ssh_certificates`,
`fast_ssh_key_lookup`, `filesystem_benchmarking`, `migrate_to_subdomain`, `moving_repositories`,
`rails_console`, `ssh_certificates`, `puma`).

Delivered as `gitlab-18-11-vault.zip` — 44 files (40 content + 4 index).

## Batch 2 — CI/CD core concepts (2026-09-02)

User asked "how about gitlab ci/cd related?" as a follow-up. Converted the core-concept slice
of `docs.gitlab.com/ci/` (~20 of the ~200 pages in that tree; same batching approach as batch 1
— one manageable slice per session rather than the full section):

`ci/` (index), `ci/pipelines/`, `ci/jobs/`, `ci/runners/`, `ci/variables/`,
`ci/environments/`, `ci/caching/`, `ci/components/`, `ci/secrets/`, `ci/debugging/`,
`ci/quick_start/`.

Two pages were attempted and dropped: `ci/docker/` is a thin landing stub with no content of
its own (just links to two unscraped sub-pages) and wasn't worth a vault file; `ci/pipelines/
pipeline_security/` returns GitLab's sign-in page when scraped (not a real doc page, likely
requires auth or the URL doesn't resolve as expected) and was dropped from scope.

Delivered as `gitlab-18-11-ci-cd-vault.zip` — the full vault as of this batch (85 files:
80 content + 5 index; 41 new content files under `ci-cd/` versus batch 1's 44).

```
vault/
  index.md
  by-subject/gitlab/
    index.md
    release-notes/            (batch 1, unchanged)
    maintain/                 (batch 1, unchanged)
    ci-cd/                    (new in batch 2)
      index.md
      ci-get-started.md (+ -step-4-use-ci-cd-components)
      quick-start.md
      pipelines.md (+ -configure-a-pipeline, -ref-specs-for-runners,
        -trigger-a-pipeline-when-an-upstream-project-is-reb)
      jobs.md (+ -view-jobs-in-a-pipeline, -cancel-jobs)
      runners.md
      variables.md (+ -ci-cd-variable-security, -allow-ci-cd-variable-expansion,
        -exporting-variables)
      environments.md (+ -deployment-tier-of-environments,
        -stop-an-environment-after-a-certain-time-period,
        -environment-incident-management)
      caching.md (+ -cache-key-names, -troubleshooting)
      components.md (+ -use-a-component, -component-versions,
        -use-component-context-in-components, -write-a-clear-readme-md,
        -avoid-hard-coding-instance-or-project-specific-val,
        -replace-hardcoded-values-with-inputs, -view-the-ci-cd-catalog,
        -view-component-usage-details, -publish-a-component-project,
        -unpublish-a-component-project, -convert-a-ci-cd-template-to-a-component,
        -ci-cd-component-security-best-practices, -troubleshooting)
      secrets.md
      debugging.md (+ -job-configuration-issues, -pipeline-errors)
```

## Format

YAML frontmatter (title, category, audience: agent, tags, source_url, last_reviewed,
verified_against, task, relates_to) + gnosis-styled body. `category` is one of `release-notes` /
`maintain` / `ci-cd` (matching the user's 5 source-section names: release-notes, ci-cd,
administer, maintain, configure — one category per source section, per the user's stated
preference). `tags` includes `gitlab-18.11` on every file. `verified_against: GitLab v18.11.11-ee`
(the user's running version) on every file, not just the generic `GitLab v18.11` from the docs
site. `last_reviewed: 2026-09-02`.

Release notes (batch 1): source page is one big page with H2 = feature category, H3 = individual
feature — H3 promoted to H2 in the vault file, packed to the 2-4KB target. "Notable Contributor"
and "Related topics" H2 sections were dropped as non-administration content.

Maintain (batch 1) and ci-cd (batch 2): each source page became 1+ files depending on size —
large pages (`gitlab-sshd`, `rails_console`, `puma`, `variables`, `environments`, `components`)
split by H2 (with H3 promotion to H2 for any oversized H2 block); small pages (`runners`,
`secrets`) stayed as one file. `secrets.md` needed a small `build.py` fix: pages with no H2
sections at all (just an H1 + intro) previously produced zero output files — fixed to write the
preamble alone as a single file.

## Cleaning applied

- Stripped the "Help us learn about your current experience..." survey link + `* * *` divider
  that Firecrawl's markdown export carried from every page.
- Stripped inline `[Permalink](...)` heading-anchor links (present on every GitLab docs H2/H3).
- Unescaped `\#`, `\|`, `\.` (Firecrawl escaped these inconsistently in the raw markdown).
- Stripped "Was this page helpful?YesNo" footer.
- Batch 2 only: stripped `History` changelog blocks (feature-flag/GA-date bullet lists) from
  `components.md` — administratively irrelevant noise, same spirit as the release-notes
  "Notable Contributor" drop in batch 1.

## Validation done

Batch 1: 44 files, all checks passed (frontmatter, fence balance, size, wikilinks — 2 files
slightly over the 4.2KB soft cap where a single section didn't split cleanly).

Batch 2: full vault re-validated at 85 files (80 content + 5 index), all checks passed. One
validator fix needed: GitLab's own CI/CD expression syntax `$[[ inputs.foo ]]` (used throughout
`components.md` and `ci-get-started.md`) matches the `[[...]]` wikilink regex but isn't a gnosis
wikilink — `validate.py`'s wikilink check now excludes `$`-prefixed matches (real gnosis
wikilinks are never `$`-prefixed) rather than flagging these as broken links.

## Remaining work (future batches)

Not yet converted — do NOT re-scope down, the user asked for full section crawls, just batched:

- **`ci-cd`** category: ~180 more pages in `docs.gitlab.com/ci/`, notably the full YAML keyword
  reference at `docs.gitlab.com/ci/yaml/` (~290KB, too large for one Firecrawl scrape call —
  needs its own dedicated batch and likely 70-100 gnosis files on its own), `ci/docker/
  using_docker_images/` and `using_docker_build/`, the CI/CD Catalog UI docs, and per-feature
  deep dives (review apps, merge trains, downstream pipelines, deployment safety, etc.).
- **`administer`** category: `docs.gitlab.com/administration/` (377 source pages, superset that
  includes everything under `administration/configure/`). Decide at conversion time whether
  `configure` should be split out as its own vault category matching the user's original 5-way
  split, or folded into `administer` since GitLab's own site doesn't separate them structurally.

Suggested batching: one category (or sub-slice, for the two big remaining ones) per session,
decided with the user at the start of that session.

## Build scripts (not included in the delivered zips)

`build.py` — fence-aware H2/H3 greedy packer (2-4.2KB target), frontmatter generator, the
release-notes-specific H2-category/H3-feature splitter, and the generic page splitter used for
both `maintain/` and `ci-cd/`.
`validate.py` — checks min size, frontmatter completeness, fence balance, wikilink resolution
(now `$`-prefix aware, see above), oversized files/blocks.
Both work from `/tmp/gitlab-vault/raw/*.md` (page markdown fetched via Firecrawl scrape) in the
session's cloud workspace; that workspace is ephemeral, so re-running means re-fetching the
source pages (URLs are in `claude/crawl-manifest.md`) and re-running `build.py`.
