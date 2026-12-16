---
title: "CLI: Environment"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/cli.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use CLI: Environment."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-cli.md
---

# CLI

> Source: https://www.agent-memory.dev/docs/cli.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use CLI: Environment.

## Environment

| Variable | Effect |
| - | - |
| AGENTMEMORY\_URL | Full REST base URL, honored by status, doctor, hooks, and the MCP shim. With AGENTMEMORY\_SECRET set on a non-loopback http:// URL, CLI commands exit 1 before sending any request |
| AGENTMEMORY\_DATA\_DIR | State directory fallback when --data-dir is not set |
| AGENTMEMORY\_III\_VERSION | Override the engine pin for a compatible self-managed engine (default 0.25.1); automatic installation, including on Windows, requires a known checksum |
| AGENTMEMORY\_FOLLOWUP\_WINDOW\_SECONDS | Window for the smart-search follow-up diagnostic (default 30) |
The full daemon flag set lives in [Configuration](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md). Before replacing an older installation, stop it with its installed CLI and follow the [iii 0.25 upgrade guide](https://github.com/rohitg00/agentmemory/blob/main/docs/upgrades/iii-0.25.md).
