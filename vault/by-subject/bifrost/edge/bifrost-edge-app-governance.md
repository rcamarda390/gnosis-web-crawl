---
title: "Govern AI apps"
category: edge
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/edge/app-governance.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Govern AI apps."
relates_to: []
---

# Govern AI apps

> Source: https://docs.getbifrost.ai/edge/app-governance.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Govern AI apps.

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

<Frame>
  <img src="https://mintcdn.com/bifrost/60LFLR_6YbjQbw-C/media/edge/edge-apps-approval-screen.png?fit=max&auto=format&n=60LFLR_6YbjQbw-C&q=85&s=c907a1a01483a51af07fd9912f19db61" alt="Admin console for allowing or denying AI apps" width="3746" height="2628" data-path="media/edge/edge-apps-approval-screen.png" />
</Frame>

<CardGroup cols={2}>
  <Card title="Allow what you trust" icon="circle-check">
    Permit the AI apps your organization has approved. They run normally, with every request governed through Bifrost.
  </Card>

  <Card title="Block the rest" icon="ban">
    Keep unapproved AI apps off company machines so sensitive data never reaches an ungoverned tool.
  </Card>
</CardGroup>

## Approval workflow

If Bifrost edge detects a new app or MCP server, it will automatically request approval from the admin console. In the settings, you can configure if apps or MCP servers should be allowed or blocked when they are in pending state.

## What users see

When an app is allowed, the experience is seamless: people use it exactly as before, and Edge governs the traffic in the background. When an app is blocked, the user gets a clear signal that it is not permitted on a company machine, so there is no confusion about why something is unavailable.

<Frame>
  <img src="https://mintcdn.com/bifrost/60LFLR_6YbjQbw-C/media/edge/edge-app-policy.png?fit=max&auto=format&n=60LFLR_6YbjQbw-C&q=85&s=3ded0e10eac38a67bca7eae9eab9dd8a" alt="User view when an AI app is blocked by policy" width="2508" height="1890" data-path="media/edge/edge-app-policy.png" />
</Frame>

<Note>
  App policy is centrally managed, so updates roll out to the whole organization at once. There is no need to revisit individual machines when your approved-app list changes.
</Note>

***

## Next steps

* Extend the same control to tools inside apps in [Govern MCP servers](/edge/mcp-governance).
* See which apps Edge can govern in [Supported applications](/edge/supported-applications).
* Plan your rollout in [Deploy with MDM](/edge/deployment-mdm).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
