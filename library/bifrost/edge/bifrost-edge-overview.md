---
title: "Bifrost Edge"
category: edge
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/edge/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Bifrost Edge."
relates_to:
---

# Bifrost Edge

> Source: https://docs.getbifrost.ai/edge/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Bifrost Edge.

> Governance for AI on every machine. Bifrost Edge runs on every computer of your organization and routes all AI traffic - chat apps, browser AI, coding agents, and MCP servers - through your Bifrost so security and compliance stay intact everywhere.

Bifrost edge

Bifrost Edge extends your AI gateway all the way to the endpoint. Instead of relying on every user to point their tools at Bifrost, Edge runs quietly on each machine and brings all AI traffic under governance automatically: desktop chat apps, AI in the browser, coding agents in the terminal and IDE, and the MCP servers those tools connect to. Your existing virtual keys, budgets, audit logs, and guardrails now apply to the AI people actually use, not just the traffic that happened to be configured.

> [!NOTE]
>
> Bifrost Edge runs natively on macOS macOS, Windows Windows, and Linux Linux.

```mermaid theme={null}
flowchart LR
    subgraph Laptop["Every computer in your organization"]
        Apps["AI apps and surfaces<br/>Claude Desktop and Claude Code<br/>ChatGPT app and ChatGPT web<br/>Codex, Cursor, Antigravity<br/>MCP servers in each app"]
        Edge["Bifrost Edge"]
        Apps --> Edge
    end

    subgraph Company["Your Bifrost"]
        GW["Gateway and governance<br/>virtual keys and budgets<br/>audit logs and guardrails"]
    end

    Edge -- "routed AI traffic" --> GW
    GW -- "policies, app and MCP allow / deny, config sync" --> Edge
```

## Why Edge

> [card] End shadow AI
>
> Bring the AI tools users already use under governance, without asking anyone to reconfigure their apps.

> [card] Zero per-app setup
>
> No base URLs to change, no SDKs to swap. Edge routes traffic transparently the moment it is installed.

> [card] Compliance everywhere
>
> Every request inherits your audit logging, budgets, and guardrails - on the laptop, not just in the data center.

## What you can do with Edge

> [card] [How it works](by-subject/bifrost/edge/bifrost-edge-how-it-works.md)
>
> The user experience: one browser sign-in, a menu-bar agent, and every AI request routed through Bifrost.

> [card] [Govern AI apps](by-subject/bifrost/edge/bifrost-edge-app-governance.md)
>
> Decide which AI applications are allowed on company machines, and what happens when one is blocked.

> [card] [Govern MCP servers](by-subject/bifrost/edge/bifrost-edge-mcp-governance.md)
>
> See every MCP server configured across your fleet and allow or deny each one, enforced on the device.

> [card] [Security & guardrails](by-subject/bifrost/edge/bifrost-edge-security.md)
>
> Your guardrails - PII, secrets, content safety, and more - apply to AI traffic from every app, out of the box.

> [card] [Admin controls](by-subject/bifrost/edge/bifrost-edge-admin-devices.md)
>
> Manage your fleet from one dashboard: devices, app and MCP approvals, and central configuration.

> [card] [Deploy with MDM](by-subject/bifrost/edge/bifrost-edge-deployment-mdm.md)
>
> Roll Edge out silently to every machine through Jamf, Intune, or Kandji with a managed configuration.

> [card] [Supported applications](by-subject/bifrost/edge/bifrost-edge-supported-applications.md)
>
> The full list of AI apps and surfaces Edge governs today, plus how to request a new one.

## How it fits with Bifrost

Edge is the endpoint layer of the same platform that powers the [Bifrost gateway](by-subject/bifrost/general/bifrost-overview.md) and [Bifrost Enterprise](by-subject/bifrost/enterprise/bifrost-enterprise-overview.md). The governance you already configure - virtual keys, budgets, rate limits, guardrails, and audit logs - is exactly what Edge enforces on each machine. There is nothing new to learn on the policy side: Edge simply extends the reach of the controls you already trust to the AI running on every desk.

## Next steps

* See the day-to-day experience in [How it works](by-subject/bifrost/edge/bifrost-edge-how-it-works.md).
* Apply your guardrails everywhere in [Security & guardrails](by-subject/bifrost/edge/bifrost-edge-security.md).
* Plan a rollout in [Deploy with MDM](by-subject/bifrost/edge/bifrost-edge-deployment-mdm.md).
* Check coverage in [Supported applications](by-subject/bifrost/edge/bifrost-edge-supported-applications.md).
* Want in? Use the alpha CTA at the top of this page.
