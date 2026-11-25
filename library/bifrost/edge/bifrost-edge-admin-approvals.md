---
title: "Approvals"
category: edge
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/edge/admin-approvals.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Approvals."
relates_to:
---

# Approvals

> Source: https://docs.getbifrost.ai/edge/admin-approvals.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Approvals.

> Review the AI apps and MCP servers discovered across your fleet and approve or deny each one.

Edge discovers the AI apps and MCP servers configured on each machine and collects them into two catalogs: one for apps and one for MCP servers. The Approvals dashboard is where you review those catalogs and decide what is allowed.

Approvals dashboard showing app and MCP server catalogs with status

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

AI app catalog with approval controls

## MCP servers

The MCP server catalog lists every server discovered across the fleet, with its name, how it connects (local command or remote URL), and the tools it exposes. Each entry has a status, the user who last changed it, and an optional note.

MCP server catalog showing tools and approval controls

## Approving and denying

You can approve or deny a single entry and add a note, or act on many entries at once, including everything in a given status (for example, denying all pending MCP servers).

## Next steps

* See which machines have a given app or server in [Devices](by-subject/bifrost/edge/bifrost-edge-admin-devices.md).
* Review the end-user behavior in [Govern AI apps](by-subject/bifrost/edge/bifrost-edge-app-governance.md) and [Govern MCP servers](by-subject/bifrost/edge/bifrost-edge-mcp-governance.md).
