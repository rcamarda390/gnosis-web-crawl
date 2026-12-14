---
title: "agentmemory README: Other agents"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: Other agents."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-12.md
  - by-subject/agentmemory/general/agentmemory-readme-14.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: Other agents.

## Other agents

Start the memory server: npx -y @agentmemory/agentmemory@latest

#### Native skills via npx skills add

The repository includes 18 skills. Install them once per host. Skip the separate install when a plugin already supplies them or you used the Hermes, OpenClaw, Pi or Oh My Pi connector. To choose a host and skills interactively, run the first command. The second targets one host directly.

```bash
npx skills add rohitg00/agentmemory
npx skills add rohitg00/agentmemory -y -a warp
```

Restart or reload the host and check its skill picker. Skills teach the agent when to use a tool. Connect MCP or a native provider separately. If you copy skills manually, include the supporting files in each [skill directory](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/).

| Task | Skills |
| --- | --- |
| Save and recover a decision | [remember](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/remember/SKILL.md), [recall](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/recall/SKILL.md), [forget](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/forget/SKILL.md) |
| Continue a session or record a correction | [session-history](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/session-history/SKILL.md), [recap](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/recap/SKILL.md), [handoff](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/handoff/SKILL.md), [lesson](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/lesson/SKILL.md) |
| Trace a change | [commit-context](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/commit-context/SKILL.md), [commit-history](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/commit-history/SKILL.md) |
| Decide what to keep or verify | [memory-discipline](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/memory-discipline/SKILL.md) |
| Extend the system | [Architecture](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/agentmemory-architecture/SKILL.md), [writing a skill](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/write-agentmemory-skill/SKILL.md) |
| Share a decision or resume a leased job | [agentmemory-workspaces](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/agentmemory-workspaces/SKILL.md) |
| Check setup or available tools | [Connectors](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/agentmemory-agents/REFERENCE.md), [hooks](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/agentmemory-hooks/REFERENCE.md), [config](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/agentmemory-config/REFERENCE.md), [MCP](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/agentmemory-mcp-tools/REFERENCE.md), [REST](https://github.com/rohitg00/agentmemory/blob/v0.9.36/plugin/skills/agentmemory-rest-api/REFERENCE.md) |

## Other agents (cont. 1)

#### Standard MCP block

For hosts with an mcpServers object, merge just the agentmemory entry. Preserve existing servers. For Codex, OpenCode and other hosts with a different schema, use the connector or the corresponding setup below.

```json
{
  "mcpServers": {
    "agentmemory": {
      "command": "npx",
      "args": ["-y", "@agentmemory/mcp"]
    }
  }
}
```

The shim defaults to http://localhost:3111 and can use the generated local secret. For a remote personal server, pass AGENTMEMORY_URL and AGENTMEMORY_SECRET through the host's environment or credential store. Environment placeholder syntax varies by host. For delegated access, configure [workspace MCP](by-subject/agentmemory/docs/agentmemory-docs-workspaces.md) instead.
