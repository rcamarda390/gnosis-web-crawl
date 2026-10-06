# Web crawl & version tracking manifest

Purpose: check this before re-crawling any URL for this project. Every batch that scrapes
pages for the vault adds its rows here — URL, the version the output was stamped with, the
date scraped, and which output file(s) it became. If a URL below is already covered by the
version you need, reuse the existing vault file instead of re-scraping.

## GitLab (subject: `gitlab`, verified_against tracked per-file)

Vault location: `by-subject/gitlab/`. Conversion logs: `claude/gitlab-18-11-vault-conversion.md`
(batch 1, batch 2), this file is the crawl-level index across all GitLab batches.

| URL | Category | Version stamped | Date crawled | Output file(s) |
| --- | --- | --- | --- | --- |
| `docs.gitlab.com/releases/18/gitlab-18-11-released/` | release-notes | GitLab v18.11.11-ee | 2026-09-02 | `release-notes/release-18-11-*.md` (12 files) |
| `docs.gitlab.com/administration/operations/gitlab_sshd` | maintain | GitLab v18.11.11-ee | 2026-09-02 | `maintain/gitlab-sshd*.md` (5 files) |
| `docs.gitlab.com/administration/operations/gitlab_sshd_ssh_certificates` | maintain | GitLab v18.11.11-ee | 2026-09-02 | `maintain/gitlab-sshd-ssh-certificates*.md` (3 files) |
| `docs.gitlab.com/administration/operations/fast_ssh_key_lookup` | maintain | GitLab v18.11.11-ee | 2026-09-02 | `maintain/fast-ssh-key-lookup*.md` (3 files) |
| `docs.gitlab.com/administration/operations/ssh_certificates` | maintain | GitLab v18.11.11-ee | 2026-09-02 | `maintain/ssh-certificates*.md` (2 files) |
| `docs.gitlab.com/administration/operations/filesystem_benchmarking` | maintain | GitLab v18.11.11-ee | 2026-09-02 | `maintain/filesystem-benchmarking.md` |
| `docs.gitlab.com/administration/operations/migrate_to_subdomain` | maintain | GitLab v18.11.11-ee | 2026-09-02 | `maintain/migrate-to-subdomain.md` |
| `docs.gitlab.com/administration/operations/moving_repositories` | maintain | GitLab v18.11.11-ee | 2026-09-02 | `maintain/moving-repositories*.md` (3 files) |
| `docs.gitlab.com/administration/operations/rails_console` | maintain | GitLab v18.11.11-ee | 2026-09-02 | `maintain/rails-console*.md` (5 files) |
| `docs.gitlab.com/administration/operations/puma` | maintain | GitLab v18.11.11-ee | 2026-09-02 | `maintain/puma*.md` (5 files) |
| `docs.gitlab.com/ci/` | ci-cd | GitLab v18.11.11-ee | 2026-09-02 | `ci-cd/ci-get-started*.md` (2 files) |
| `docs.gitlab.com/ci/pipelines/` | ci-cd | GitLab v18.11.11-ee | 2026-09-02 | `ci-cd/pipelines*.md` (4 files) |
| `docs.gitlab.com/ci/jobs/` | ci-cd | GitLab v18.11.11-ee | 2026-09-02 | `ci-cd/jobs*.md` (3 files) |
| `docs.gitlab.com/ci/runners/` | ci-cd | GitLab v18.11.11-ee | 2026-09-02 | `ci-cd/runners.md` |
| `docs.gitlab.com/ci/variables/` | ci-cd | GitLab v18.11.11-ee | 2026-09-02 | `ci-cd/variables*.md` (4 files) |
| `docs.gitlab.com/ci/environments/` | ci-cd | GitLab v18.11.11-ee | 2026-09-02 | `ci-cd/environments*.md` (4 files) |
| `docs.gitlab.com/ci/caching/` | ci-cd | GitLab v18.11.11-ee | 2026-09-02 | `ci-cd/caching*.md` (3 files) |
| `docs.gitlab.com/ci/components/` | ci-cd | GitLab v18.11.11-ee | 2026-09-02 | `ci-cd/components*.md` (14 files) |
| `docs.gitlab.com/ci/secrets/` | ci-cd | GitLab v18.11.11-ee | 2026-09-02 | `ci-cd/secrets.md` |
| `docs.gitlab.com/ci/debugging/` | ci-cd | GitLab v18.11.11-ee | 2026-09-02 | `ci-cd/debugging*.md` (3 files) |
| `docs.gitlab.com/ci/quick_start/` | ci-cd | GitLab v18.11.11-ee | 2026-09-02 | `ci-cd/quick-start.md` |

### Attempted but not converted this batch

- `docs.gitlab.com/ci/docker/` — scraped, but the page is a thin landing stub (two bullet
  links to `using_docker_images/` and `using_docker_build/`, neither scraped yet). Not
  worth its own vault file; not in the manifest above as "crawled" since no output exists.
- `docs.gitlab.com/ci/pipelines/pipeline_security/` — this URL 404s / redirects to the
  GitLab sign-in page when scraped, not a real doc page. Dropped from scope.

### Mapped but not yet crawled (discovered via `firecrawl_map`, 2026-09-02)

- `docs.gitlab.com/administration/` tree: 377 pages (includes everything under
  `administration/configure/` — it is not a separate tree). Not started.
- `docs.gitlab.com/ci/` tree: ~200 pages total; ~20 core-concept pages converted in the
  2026-09-02 ci-cd batch above. Remaining ~180 pages not started, including the full YAML
  keyword reference (`docs.gitlab.com/ci/yaml/` — ~290KB on its own, too large to scrape
  inline in one call, needs its own dedicated batch), `ci/docker/using_docker_images/` and
  `using_docker_build/`, the CI/CD Catalog UI docs, and per-feature deep dives (review apps,
  merge trains, downstream pipelines, etc.).

## Cline (subject: `cline`)

Vault location: (delivered as separate zips, not yet merged into a shared vault root).
Conversion log: `claude/cline-configurations-vault-conversion.md`.

Source: `docs.cline.bot`, Configurations nav group only (9 pages — exact URLs in that log,
discovered via `docs.cline.bot/llms.txt`). Scraped once on 2026-08-28; two output builds
(`cline-4.1.16`, `cline-4.0.12`) relabel the SAME scrape with different `verified_against`
tags — see that log's caveat: this is NOT a real re-scrape of two different Cline releases.
If real version-specific content is ever needed, that requires an actual second crawl.

## Headroom (subject: `headroom-ai`)

Vault location: (delivered as a separate zip). Conversion log:
`claude/headroom-vault-conversion.md`.

Source: `headroom-docs.vercel.app/docs`, entire site, 49 pages, scraped once on 2026-08-28.
No version stamp used (Headroom docs aren't versioned the way GitLab's are).
