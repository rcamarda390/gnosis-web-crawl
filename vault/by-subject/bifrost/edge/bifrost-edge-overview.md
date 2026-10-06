---
title: "Bifrost Edge"
category: edge
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/edge/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Bifrost Edge."
relates_to: ["bifrost-edge-overview-2"]
---

# Bifrost Edge

> Source: https://docs.getbifrost.ai/edge/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Bifrost Edge.

> Governance for AI on every machine. Bifrost Edge runs on every computer of your organization and routes all AI traffic - chat apps, browser AI, coding agents, and MCP servers - through your Bifrost so security and compliance stay intact everywhere.

<Frame>
  <img src="https://mintcdn.com/bifrost/Rlyk_CaVXv2CLvLo/media/edge/edge-hero.png?fit=max&auto=format&n=Rlyk_CaVXv2CLvLo&q=85&s=2d85ef65acca04a4ca4f1526803f8dcd" alt="Bifrost edge" width="2740" height="1670" data-path="media/edge/edge-hero.png" />
</Frame>

***

Bifrost Edge extends your AI gateway all the way to the endpoint. Instead of relying on every user to point their tools at Bifrost, Edge runs quietly on each machine and brings **all** AI traffic under governance automatically: desktop chat apps, AI in the browser, coding agents in the terminal and IDE, and the MCP servers those tools connect to. Your existing virtual keys, budgets, audit logs, and guardrails now apply to the AI people actually use, not just the traffic that happened to be configured.

## Bifrost Edge (continued 1)

<Note>
  Bifrost Edge runs natively on <img src="https://mintcdn.com/bifrost/60LFLR_6YbjQbw-C/media/edge/mac.png?fit=max&auto=format&n=60LFLR_6YbjQbw-C&q=85&s=6d003db58b29352dc0810fb3e2ca872d" alt="macOS" height="16" style={{display:'inline',height:'1.1em',margin:'0 0.15em',verticalAlign:'-0.15em'}} noZoom data-path="media/edge/mac.png" /> **macOS**, <img src="https://mintcdn.com/bifrost/60LFLR_6YbjQbw-C/media/edge/windows.png?fit=max&auto=format&n=60LFLR_6YbjQbw-C&q=85&s=739e9d4cde56c614dece60abe5a028f0" alt="Windows" height="16" style={{display:'inline',height:'1.1em',margin:'0 0.15em',verticalAlign:'-0.15em'}} noZoom data-path="media/edge/windows.png" /> **Windows**, and <img src="https://mintcdn.com/bifrost/60LFLR_6YbjQbw-C/media/edge/linux.png?fit=max&auto=format&n=60LFLR_6YbjQbw-C&q=85&s=affb17481e9900abef708655a3372f4c" alt="Linux" height="16" style={{display:'inline',height:'1.1em',margin:'0 0.15em',verticalAlign:'-0.15em'}} noZoom data-path="media/edge/linux.png" /> **Linux**.
</Note>

```mermaid theme={null}
flowchart LR
    subgraph Laptop["Every computer in your organization"]
        Apps["AI apps and surfaces<br/>Claude Desktop and Claude Code<br/>ChatGPT app and ChatGPT web<br/>Codex, Cursor, Gemini<br/>MCP servers in each app"]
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

<CardGroup cols={3}>
  <Card title="End shadow AI" icon="eye-slash">
    Bring the AI tools users already use under governance, without asking anyone to reconfigure their apps.
  </Card>

  <Card title="Zero per-app setup" icon="wand-magic-sparkles">
    No base URLs to change, no SDKs to swap. Edge routes traffic transparently the moment it is installed.
  </Card>

  <Card title="Compliance everywhere" icon="shield-check">
    Every request inherits your audit logging, budgets, and guardrails - on the laptop, not just in the data center.
  </Card>
</CardGroup>

***
