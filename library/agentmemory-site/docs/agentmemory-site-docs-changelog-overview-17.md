---
title: "agentmemory changelog and release notes: New features"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/changelog/overview.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory changelog and release notes: New features."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-changelog-overview-16.md
---

# agentmemory changelog and release notes

> Source: https://www.agent-memory.dev/docs/changelog/overview.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory changelog and release notes: New features.

## New features

\* \*\*agentmemory connect \*\* — automated native-plugin install, launched with 8 agents.
\* \*\*Interactive onboarding\*\* — splash, agent grid, provider picker, smart-defaults preferences.
\* \*\*doctor v2\*\* — interactive Fix/Skip prompts plus --all auto-fix for CI.
\* \*\*agentmemory remove\*\* — clean uninstall with a destruction-plan confirmation.
The same-day v0.9.16 follow-up added the 5-port ready panel and wired onboarding through the same connect adapters.
\*\*May 9, 2026\*\*
Search-recall correctness patch, and the release that \*\*pinned iii-engine to v0.11.2\*\* — newer engines moved to a worker model agentmemory hasn't been refactored for, so startup refuses to adopt them. The pin still stands; AGENTMEMORY\_III\_VERSION overrides it at your own risk. Also: hard guard against silent vector-index corruption, BM25 indexing fixed for memory\_save, and four Hermes plugin fixes.
\*\*April 18, 2026\*\*
Visibility and correctness milestone: landing site, filesystem connector, standalone MCP now talks to the running server instead of a private store, health checks stop crying wolf, and the audit trail closes its last gap.
\*\*April 12, 2026\*\*
\*\*Six security fixes for default deployments\*\* — users on v0.8.1 or earlier should upgrade immediately. Also growth features and a README redesign. Details in the [GitHub changelog](https://github.com/rohitg00/agentmemory/blob/main/CHANGELOG.md).
