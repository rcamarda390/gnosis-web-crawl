---
title: "Security: Supply chain"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/security.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Security: Supply chain."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-security.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-security-2.md
---

# Security

> Source: https://www.agent-memory.dev/docs/security.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Security: Supply chain.

## Supply chain

The automatic engine installer verifies the downloaded archive against a SHA-256 pinned per platform before extracting it, and refuses to install an unpinned version or platform. npm run engine:hashes refreshes those pins. The deploy Dockerfiles check the copied iii binary against the III\_VERSION build argument before the image can build, and the CI workflow that builds and tests releases runs with read-only permissions.

## Other safeguards

| Behavior | What it prevents |
| - | - |
| mem::governance-bulk dry run requires the same filter as a live delete | An empty filter is refused on both calls, so a dry run cannot preview deleting the whole store. See [governance](by-subject/agentmemory-site/docs/agentmemory-site-docs-governance.md) |
| Generated Compose configuration is private (mode 0600) | Redis credentials and configured worker secrets can appear in the manifest and filtered environment file; protect these files and their backups |
| GET /agentmemory/profile writes no audit entry | Only an explicit team share is audited, not a profile read |
