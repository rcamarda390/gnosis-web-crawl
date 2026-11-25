---
title: "codeburn sync: What Gets Sent (cont. 1)"
category: docs
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/docs/sync/README.md
last_reviewed: 2026-11-25
verified_against: "codeburn@3ebcfb1 (2026-10-11)"
task: "Use codeburn sync: What Gets Sent (cont. 1)."
relates_to:
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-sync-readme.md
  - by-subject/codeburn-repo/docs/codeburn-repo-docs-sync-readme-3.md
---

# codeburn sync

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/docs/sync/README.md · Verified against: codeburn@3ebcfb1 (2026-10-11) · Last reviewed: 2026-11-25 · Task: Use codeburn sync: What Gets Sent (cont. 1).

## What Gets Sent (cont. 1)

The three lineage fields appear only when your AI tool itself recorded the relationship on disk (today: Claude subagent transcripts and Kimi Code subagent sessions). They are never inferred from timing, shared projects, or directories, and they contain no prompt, title, raw session or agent id, or path: ai.work_unit_id is the same SHA-256 derivation the trace id already uses. A session whose parent was not observed (for example, outside the synced window) stays separate rather than being guessed into a group, and a session with no recorded lineage carries none of the three fields.

## Git attribution (opt-in: --attribution)

codeburn sync push --attribution additionally sends the session→commit correlation that codeburn yield computes locally, so the backend can join AI usage to git activity without git hooks. Two extra span types are emitted:

codeburn.session.attribution — one per session with joinable evidence:

| Field | Example | Description |
|---|---|---|
| ai.project | my-app | Repository basename derived from normalized git.repo; omitted for PR-only evidence |
| git.repo | github.com/acme/widget | Normalized origin remote (credentials and ports stripped) |
| git.pr_links | ["…/pull/12"] | PR URLs captured for the session |
| git.commit_count | 2 | Number of attributed commits |

If usage and attribution spans for the same trace carry different safe project
basenames, the repository basename from attribution is authoritative for project
aggregation. The provider-recorded cwd basename on the usage span is a
provisional label and must not create a second project bucket.

codeburn.commit — one per commit attributed to a session:

| Field | Example | Description |
|---|---|---|
| git.sha | 4f2a… | Commit SHA |
| git.in_main | true | Whether the commit landed in the main branch |
| git.was_reverted | false | Whether a later commit reverted it |

## Git attribution (opt-in: --attribution) (cont. 1)

Attribution is inferred (timestamp-window correlation, the same heuristic as codeburn yield); the resource attribute codeburn.attribution_methodology: timestamp-window marks it as such. State transitions (a commit merging to main, or being reverted) are re-sent automatically on later pushes — receivers should upsert commits by (git.repo, git.sha) and session spans by traceId (the same id usage spans already carry; latest state wins). When a commit migrates to a later-parsed session with a tighter window, the losing session re-emits with git.commit_count: 0 (a retraction), so summing git.commit_count across upserted session rows never double-counts. Retractions fire only when the commit was won by another session — commits that merely age out of the --since window are not retracted, so a previously-synced count stays correct. Session spans also re-emit when an ongoing session's window grows, keeping the span end time current.

With --attribution, normalized repo remote URLs, commit SHAs, commit timestamps (span start times), PR URLs, and the merged/reverted booleans leave your machine — plus the same pseudonymous codeburn.device_id resource attribute the usage spans carry. PR links are rebuilt client-side from scheme + host + path only (userinfo, query strings, and fragments are dropped; https, /org/repo/pull/N path, bounded length, max 20 per session), and the repo identity itself passes a strict hostname/path allow-list before sending — malformed or transport-helper remotes (ext::…, codecommit::…) are rejected outright rather than parsed. Precisely what is and is not sent:
