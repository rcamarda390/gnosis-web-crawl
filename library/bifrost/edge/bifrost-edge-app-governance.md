---
title: "Govern AI apps"
category: edge
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/edge/app-governance.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Govern AI apps."
relates_to:
---

# Govern AI apps

> Source: https://docs.getbifrost.ai/edge/app-governance.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Govern AI apps.

> Decide which AI applications are allowed on company machines. Bifrost Edge gives admins fleet-wide control over AI app usage, with clear behavior for users when an app is permitted or blocked.

Not every AI app belongs on every machine. Bifrost Edge lets administrators decide which AI applications are permitted across the organization and enforces that decision on each device. Allowed apps run normally, fully governed through Bifrost. Disallowed apps are blocked before any data leaves the machine.

```mermaid theme={null}
flowchart TD
    A[Admin sets app policy in Bifrost] --> B[Edge syncs policy to every machine]
    B --> C{App allowed?}
    C -- Yes --> D[App runs, traffic routed through Bifrost]
    C -- No --> E[App is blocked on the device]
```

## Set policy once, enforce everywhere

Administrators manage AI app policy centrally in Bifrost. Edge picks up changes automatically on each machine, so allowing or blocking an app takes effect across the fleet without touching individual devices or asking users to do anything.

Admin console for allowing or denying AI apps

> [card] Allow what you trust
>
> Permit the AI apps your organization has approved. They run normally, with every request governed through Bifrost.

> [card] Block the rest
>
> Keep unapproved AI apps off company machines so sensitive data never reaches an ungoverned tool.

## Approval workflow

If Bifrost edge detects a new app or MCP server, it will automatically request approval from the admin console. In the settings, you can configure if apps or MCP servers should be allowed or blocked when they are in pending state.

## What users see

When an app is allowed, the experience is seamless: people use it exactly as before, and Edge governs the traffic in the background. When an app is blocked, the user gets a clear signal that it is not permitted on a company machine, so there is no confusion about why something is unavailable.

User view when an AI app is blocked by policy

> [!NOTE]
>
> App policy is centrally managed, so updates roll out to the whole organization at once. There is no need to revisit individual machines when your approved-app list changes.

## Next steps

* Extend the same control to tools inside apps in [Govern MCP servers](by-subject/bifrost/edge/bifrost-edge-mcp-governance.md).
* See which apps Edge can govern in [Supported applications](by-subject/bifrost/edge/bifrost-edge-supported-applications.md).
* Plan your rollout in [Deploy with MDM](by-subject/bifrost/edge/bifrost-edge-deployment-mdm.md).
