---
title: "Update and delete memories: Delete by filter, or delete everything"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/guides/update-memories.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Update and delete memories: Delete by filter, or delete everything."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-update-memories.md
---

# Update and delete memories

> Source: https://www.agent-memory.dev/docs/guides/update-memories.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Update and delete memories: Delete by filter, or delete everything.

## Delete by filter, or delete everything

To prune part of the store, use governance/bulk-delete with a filter (type, date range, project, or strength). Run it with dryRun: true first. It refuses to run without a filter, so it cannot empty the store in one call. See [Governance](by-subject/agentmemory-site/docs/agentmemory-site-docs-governance.md).

To wipe all memory data and start again with an empty store, but keep the installation and your settings:

1. Stop agentmemory: npx @agentmemory/agentmemory stop.
2. Rename the data directory, or delete it if you are sure. [Where data lives](by-subject/agentmemory-site/docs/agentmemory-site-docs-resource-use.md) lists the default path for your system. With the Redis backend, the data is in Redis instead.
3. Start agentmemory again. It creates an empty store.

~/.agentmemory is a different folder. It holds .env, the secret, and the engine, and this procedure does not touch it. Agent connections keep working. To remove agentmemory completely, use agentmemory remove; see [Clean uninstall](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md).
