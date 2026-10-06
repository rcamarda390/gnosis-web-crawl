---
title: "Approvals"
category: edge
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/edge/admin-approvals.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Approvals."
relates_to: []
---

# Approvals

> Source: https://docs.getbifrost.ai/edge/admin-approvals.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Approvals.

> Review the AI apps and MCP servers discovered across your fleet and approve or deny each one.

Edge discovers the AI apps and MCP servers configured on each machine and collects them into two catalogs: one for apps and one for MCP servers. The Approvals dashboard is where you review those catalogs and decide what is allowed.

<Frame>
  <img src="https://mintcdn.com/bifrost/60LFLR_6YbjQbw-C/media/edge/edge-apps-approval-screen.png?fit=max&auto=format&n=60LFLR_6YbjQbw-C&q=85&s=c907a1a01483a51af07fd9912f19db61" alt="Approvals dashboard showing app and MCP server catalogs with status" width="3746" height="2628" data-path="media/edge/edge-apps-approval-screen.png" />
</Frame>

## Statuses

Every app and MCP server has one of three statuses:

| Status | Meaning |
| - | - |
| Pending | Discovered and awaiting review. It keeps working in the meantime. |
| Approved | Explicitly allowed. |
| Denied | Blocked. Edge stops it on the device. |

A newly discovered app or MCP server is pending by default and continues to work until you deny it. Only a denied item is blocked.

## Deduplicated catalogs

The catalogs are deduplicated across the fleet, so the same MCP server configured on many machines appears once. You approve or deny it once and the decision applies wherever it appears. Decisions take effect on each device at its next check-in.

```mermaid theme={null}
flowchart LR
    A[Edge discovers apps and MCP servers] --> B[Deduplicated catalogs]
    B --> C[Admin approves or denies each entry]
    C --> D[Applied on devices at next check-in]
```

## AI apps

The app catalog lists every AI app seen across the fleet. For each app you can see its name, status, who last changed it, and an optional note.

<Frame>
  <img src="https://mintcdn.com/bifrost/60LFLR_6YbjQbw-C/media/edge/edge-apps-approval-screen.png?fit=max&auto=format&n=60LFLR_6YbjQbw-C&q=85&s=c907a1a01483a51af07fd9912f19db61" alt="AI app catalog with approval controls" width="3746" height="2628" data-path="media/edge/edge-apps-approval-screen.png" />
</Frame>

## MCP servers

The MCP server catalog lists every server discovered across the fleet, with its name, how it connects (local command or remote URL), and the tools it exposes. Each entry has a status, the user who last changed it, and an optional note.

<Frame>
  <img src="https://mintcdn.com/bifrost/60LFLR_6YbjQbw-C/media/edge/edge-mcp-approval-screen.png?fit=max&auto=format&n=60LFLR_6YbjQbw-C&q=85&s=a8fb47c086bfa8e2d9ac86fbbfb9a3ac" alt="MCP server catalog showing tools and approval controls" width="3744" height="2628" data-path="media/edge/edge-mcp-approval-screen.png" />
</Frame>

## Approving and denying

You can approve or deny a single entry and add a note, or act on many entries at once, including everything in a given status (for example, denying all pending MCP servers).

***

## Next steps

* See which machines have a given app or server in [Devices](/edge/admin-devices).
* Review the end-user behavior in [Govern AI apps](/edge/app-governance) and [Govern MCP servers](/edge/mcp-governance).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
