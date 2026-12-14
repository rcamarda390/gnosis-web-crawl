---
title: "agentmemory README: 6 Resources · 3 Prompts · 18 Skills"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: 6 Resources · 3 Prompts · 18 Skills."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-22.md
  - by-subject/agentmemory/general/agentmemory-readme-24.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: 6 Resources · 3 Prompts · 18 Skills.

## 6 Resources · 3 Prompts · 18 Skills

Resources and prompts are available through the daemon's Streamable HTTP transport and the bundled plugin bridge. The npm stdio shim described below advertises tools only.

| Type | Name | Description |
|------|------|-------------|
| Resource | agentmemory://status | Health, session count, memory count |
| Resource | agentmemory://project/{name}/profile | Per-project intelligence |
| Resource | agentmemory://project/{name}/recent | Recent observations for a project |
| Resource | agentmemory://memories/latest | Latest 10 active memories |
| Resource | agentmemory://graph/stats | Knowledge graph statistics |
| Resource | agentmemory://team/{id}/profile | Shared team profile |
| Prompt | recall_context | Search + return context messages |
| Prompt | session_handoff | Handoff data between agents |
| Prompt | detect_patterns | Analyze recurring patterns |
| Skill | /recall | Search memory |
| Skill | /remember | Save to long-term memory |
| Skill | /session-history | Recent session summaries |
| Skill | /forget | Confirm and delete selected saved memories by ID |

See native skills for the full directory, including reference skills the agent can load on demand.

## Standalone MCP

Run a stdio shim for an MCP client. It forwards tools to a reachable daemon. The fallback has its own store (default: ~/.agentmemory/standalone.json, override with STANDALONE_PERSIST_PATH); the daemon does not read it. Set AGENTMEMORY_FORCE_PROXY=1 to require the daemon and disable local fallback. Either command launches the shim:

```bash
npx -y @agentmemory/agentmemory@latest mcp   # canonical (always available)
npx -y @agentmemory/mcp                # shim package alias
```

For most hosts, use the standard MCP block. Set AGENTMEMORY_FORCE_PROXY=1 in the shim environment to require a personal daemon. For [workspace mode](by-subject/agentmemory/docs/agentmemory-docs-workspaces.md), supply only the workspace token and server origin. This mode always requires a server.

OpenCode (opencode.json):
```json
{
  "mcp": {
    "agentmemory": {
      "type": "local",
      "command": ["npx", "-y", "@agentmemory/mcp"],
      "enabled": true
    }
  },
  "plugin": ["./plugins/agentmemory-capture.ts"]
}
```

Copy the plugin file from the repo:
```bash
mkdir -p ~/.config/opencode/plugins ~/.config/opencode/commands
cp plugin/opencode/agentmemory-capture.ts ~/.config/opencode/plugins/
cp plugin/opencode/commands/*.md ~/.config/opencode/commands/
```
