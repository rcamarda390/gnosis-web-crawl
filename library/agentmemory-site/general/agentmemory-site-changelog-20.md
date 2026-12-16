---
title: "Changelog: Security"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Security."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-19.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-21.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Security.

## Security

- Request hardening (#1462, supersedes #878 by DaveCole and #922 by Srinath279). Auth on by default, origin and content type checks on writes, and confined file paths, as described under Breaking changes. Confined files are replaced only after the new content is fully written, and a destination that is a symlink is refused.
- Scrubbing on every write (#1462). Write functions run the secret scrubber on their input, and compression, summary, crystal, graph, replay, team share, session title, commit message and image description text is scrubbed before storage. New patterns cover PEM private key blocks and credentials in URLs. Stored text is escaped before it goes into the injected context block.
- Clients resolve the API secret the same way as the server (#1462): environment first, then ~/.agentmemory/.env, then the generated secret file, and the stored secret is only sent to loopback URLs.
- Supply chain (#1461). The automatic engine installer verifies the downloaded archive against a SHA-256 pinned in the CLI for each platform before extracting it, and refuses an unpinned version or platform. npm run engine:hashes refreshes the pins. Installer paths reach the shell as arguments, so a home directory containing shell syntax is never evaluated. The CI workflow runs with read-only permissions, and the deploy Dockerfiles check that the copied iii binary matches III_VERSION.
- GET /agentmemory/status serves HTML with no scripts under a strict CSP and the same bearer auth as the rest of the API (#1408).
- The Redis URL stays out of files and output (#1425).
- mem::governance-bulk cannot widen a dry run to the whole store (#1449).
- The pinned engine starts with --no-update-check and iii's anonymous usage telemetry off (#1396).
- A profile read no longer writes a share audit entry (#1433).

## Performance

- Vectors are stored per key in fill-and-roll buckets, so a save rewrites a few buckets instead of the whole index and the store no longer hits V8's string limit at about 49,000 vectors (#1416).
- Index saves are throttled and each leg reports its own state, so one failing leg no longer skips the others (#1415).
- The audit log lives in monthly scopes read newest first (#1419).
- Session start context and observation lookups use small secondary indexes instead of listing every session (#1418).
- mem::remember calls the embedding provider outside the global save lock (#1423).
- mem::patterns is bounded to recent sessions and an observation budget (#1424).
- Consolidation decay writes only rows that changed (#1417).
- The viewer stream backlog is bounded (#1420).
- Faster state saves, MALLOC_ARENA_MAX=2 for the engine on Linux, and a higher open-file limit in Docker and deploy entrypoints (#1457).
