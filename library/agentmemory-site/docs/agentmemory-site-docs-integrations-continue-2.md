---
title: "Continue: Troubleshooting"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/continue.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Continue: Troubleshooting."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-continue.md
---

# Continue

> Source: https://www.agent-memory.dev/docs/integrations/continue.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Continue: Troubleshooting.

## Troubleshooting

> [accordion] connect continue printed a block instead of writing a file
>
> This means ~/.continue/config.yaml already exists. Paste the printed block under its mcpServers: key by hand, then restart Continue.

> [accordion] agentmemory does not appear in Continue's tools
>
> Continue reads its config at startup. Reload the extension or restart the CLI. Confirm the entry is actually present under mcpServers in whichever file you edited (config.yaml takes priority over config.json when both exist).

Adapter source: src/cli/connect/continue.ts. Guideline: src/cli/connect/guidelines.ts.
