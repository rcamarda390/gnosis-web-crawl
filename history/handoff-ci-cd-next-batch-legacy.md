# Handoff: next GitLab CI/CD vault batch

Paste this whole file as the first message in a new chat to resume.

---

You're continuing a gnosis-mcp markdown vault conversion project (see this project's
`Objective`, `claude/gitlab-18-11-vault-conversion.md`, and `claude/crawl-manifest.md` —
read all three before doing anything).

## What's done so far

Two batches converted from `docs.gitlab.com` into gnosis-mcp vault format, stamped
`verified_against: GitLab v18.11.11-ee` (the user's running instance):

- Batch 1: release notes (1 page) + `administration/operations/` maintain section (9 pages)
- Batch 2: CI/CD core concepts — ~20 pages under `docs.gitlab.com/ci/` (get-started,
  pipelines, jobs, runners, variables, environments, caching, components, secrets,
  debugging, quick_start)

Current vault: 85 files (80 content + 5 index) under `by-subject/gitlab/{release-notes,
maintain,ci-cd}/`. Full details, file format, and the build/validate scripts' behavior are
in `claude/gitlab-18-11-vault-conversion.md`. Every URL ever crawled, with date and output
files, is logged in `claude/crawl-manifest.md` — check it first so you don't re-scrape
anything already covered.

## What's next: more of `docs.gitlab.com/ci/`

The `ci/` tree has ~200 pages total; only ~20 core-concept pages are converted. Remaining,
roughly in priority order:

1. **`docs.gitlab.com/ci/yaml/`** — the full YAML keyword reference. This is the single
   most useful page for an agent working with `.gitlab-ci.yml`, but it's ~290KB and a
   single `firecrawl_scrape` call will fail with a token-limit error (hit this in the
   last session). It needs to be fetched differently — options: `firecrawl_map` the
   `ci/yaml/` subpages if GitLab splits it into sub-URLs, or use `firecrawl_crawl` with
   a page-count/depth limit, or scrape it in an environment/tool that persists large
   results to a file rather than returning inline (Firecrawl did this automatically last
   time — check the tool result for a file path when scraping this URL and read it from
   disk rather than context). Once fetched, this alone will likely produce 70-100 gnosis
   files (one per keyword or logical group) — treat it as its own batch, not bundled with
   other pages.
2. **`ci/docker/using_docker_images/`** and **`ci/docker/using_docker_build/`** — the
   `ci/docker/` landing page was scraped in batch 2 but was just a stub linking to these;
   the real content wasn't fetched.
3. Everything else in the `ci/` map not yet touched — review apps, merge trains, downstream
   pipelines (parent-child, multi-project), deployment safety, the CI/CD Catalog UI docs
   (publishing/browsing components from the UI side, as opposed to the component-authoring
   docs already covered in batch 2's `components*.md`), migration guides (Bamboo, CircleCI,
   GitHub Actions, Jenkins, TeamCity). Run `firecrawl_map` on `docs.gitlab.com/ci/` again to
   get the current full page list and diff it against what's in `claude/crawl-manifest.md`
   to see what's left.

Note: `ci/pipelines/pipeline_security/` was attempted in batch 2 and resolved to GitLab's
sign-in page instead of real content — treat that as a dead URL, don't retry it as-is.

## Workflow to follow (same as both prior batches)

1. Read `claude/crawl-manifest.md` to confirm exactly what's already crawled.
2. Ask the user to scope this session's slice (don't try all ~180 remaining pages at once —
   `ci/yaml/` alone is a full batch; everything else is probably 2-3 more sessions).
3. Scrape the chosen pages with `firecrawl_scrape` (4 at a time to stay under the ~11
   req/min rate limit hit previously), clean each page's markdown (strip the Firecrawl
   survey-link noise, `[Permalink]` links, "Was this page helpful?" footer — see `clean()`
   in `build.py`), and save to `/tmp/gitlab-vault/raw/*.md`.
4. Extend `build.py` with a `convert(...)` call per new source page (category `ci-cd`, or a
   new category if this is `administer`/`configure` instead), matching the existing pattern.
   Re-run it — it's idempotent and safe to re-run over the existing vault.
5. Run `validate.py` — must pass with 0 issues before delivering.
6. Update `ci-cd/index.md` (or the relevant category index) and the subject-level
   `by-subject/gitlab/index.md` "Not yet converted" section.
7. Zip the full `vault/` dir, deliver via file to the user.
8. Update `claude/gitlab-18-11-vault-conversion.md` (append a new batch section) and
   `claude/crawl-manifest.md` (append rows for every URL crawled this session, including any
   dead/skipped URLs so they aren't retried).

## Build/validate scripts

`build.py` and `validate.py` are saved in this project at `claude/scripts/build.py` and
`claude/scripts/validate.py` — read both with `project_read` and write them to
`/tmp/gitlab-vault/build.py` / `/tmp/gitlab-vault/validate.py` (or wherever the cloud
workspace lands this session) before starting; the cloud workspace itself is ephemeral
per session, so the scripts don't survive between chats except via the project copies.
You'll also need to recreate `/tmp/gitlab-vault/raw/` (previous batches' cleaned source
pages aren't saved anywhere — only their output `.md` files are, inside the delivered
vault zips) if you want to re-run `build.py` from scratch rather than just extending it
with new `convert(...)` calls for this batch's new pages.
