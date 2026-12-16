---
title: "Pi: Configuration"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/integrations/pi.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Pi: Configuration."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-pi.md
---

# Pi

> Source: https://www.agent-memory.dev/docs/integrations/pi.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Pi: Configuration.

## Configuration

Set configuration in the environment that starts Pi:
| Variable | Default | Purpose |
| - | - | - |
| AGENTMEMORY\_URL | http://localhost:3111 | Server URL |
| AGENTMEMORY\_SECRET | Local discovery | Explicit credential; loopback URLs otherwise read ~/.agentmemory/.env, then ~/.agentmemory/secret |
| AGENTMEMORY\_CREDENTIAL\_MODE | Unset | explicit disables local credential lookup |
| AGENTMEMORY\_PROJECT\_NAME | Repository basename | Override native project scope |
| AGENTMEMORY\_TOOL\_OBSERVE | Enabled | 0 disables tool-result capture |
| AGENTMEMORY\_INJECT\_CONTEXT | Off | 1 adds file-related memory after read/write/edit calls |
| AGENTMEMORY\_PRE\_COMPACT\_BUDGET | 1500 | Context budget after compaction; 0 disables it |
The [capture filters and spool settings](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md) also apply. Bearer credentials require HTTPS for remote endpoints, redirects are refused, and remote URLs never inherit a local daemon credential.
To check offline recovery, stop AgentMemory, perform a harmless file operation in Pi, then inspect /agentmemory-status. Restart the same server and run status again; pending captures should drain. Queue limits or disk failures can still drop captures, so inspect the reported counts.
