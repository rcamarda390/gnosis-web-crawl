---
title: "Govern MCP servers"
category: edge
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/edge/mcp-governance.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Govern MCP servers."
relates_to:
---

# Govern MCP servers

> Source: https://docs.getbifrost.ai/edge/mcp-governance.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Govern MCP servers.

> See every MCP server configured across your fleet and allow or deny each one. Bifrost Edge inventories the MCP servers inside each AI app and enforces your policy directly on the device.

AI apps increasingly connect to MCP servers - external tools that can read files, call APIs, and take actions on a user's behalf. That power is useful, but it is also a blind spot: most organizations have no idea which MCP servers their users have wired into their AI tools. Bifrost Edge closes that gap. It discovers the MCP servers configured in each AI app, reports them back to you, and enforces an allow or deny decision on the machine itself.

```mermaid theme={null}
flowchart LR
    A[Edge inventories MCP servers in each app] --> B[Fleet-wide MCP inventory in Bifrost]
    B --> C[Admin allows or denies each server]
    C --> D[Edge enforces the decision on the device]
```

## See what is actually connected

Edge reads the MCP configuration of supported AI apps on each machine and builds a live inventory: which servers are configured, where, and across how many devices. For the first time you can answer "what MCP servers are running on our fleet?" with real data instead of guesswork.

Fleet-wide MCP server inventory in Bifrost

> [card] Full visibility
>
> Discover every MCP server users have configured across supported AI apps, with no manual reporting.

> [card] Per-server decisions
>
> Allow the MCP servers your organization trusts and deny the ones it does not, server by server.

## Approval workflow

If Bifrost edge detects a new app or MCP server, it will automatically request approval from the admin console. In the settings, you can configure if apps or MCP servers should be allowed or blocked when they are in pending state.

## Enforced on the device

Allowing or denying an MCP server is not just advisory. When you deny a server, Edge enforces that decision directly on each machine so the disallowed tool cannot be used, even by an app that had it configured before the policy existed.

Allowing and denying MCP servers across the fleet

> [!NOTE]
>
> MCP discovery covers the major AI apps that support MCP today, including Claude Code, Claude Desktop, Antigravity CLI, Antigravity desktop, OpenCode, Codex, and Cursor. See [Supported applications](by-subject/bifrost/edge/bifrost-edge-supported-applications.md) for the current list.

## Next steps

* Control whole apps, not just their tools, in [Govern AI apps](by-subject/bifrost/edge/bifrost-edge-app-governance.md).
* Review coverage in [Supported applications](by-subject/bifrost/edge/bifrost-edge-supported-applications.md).
* Roll Edge out to every machine in [Deploy with MDM](by-subject/bifrost/edge/bifrost-edge-deployment-mdm.md).
