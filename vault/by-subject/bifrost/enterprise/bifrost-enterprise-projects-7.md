---
title: "Projects: Configuration (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/projects.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Projects: Configuration (cont. 1)."
relates_to: ["bifrost-enterprise-projects", "bifrost-enterprise-projects-6", "bifrost-enterprise-projects-8"]
---

# Projects

> Source: https://docs.getbifrost.ai/enterprise/projects.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Projects: Configuration (cont. 1).

## Configuration (cont. 1)

    5. **Access rule.** Choose **Restrict** or **Extend**. The card explains the consequence of each, including that a Restrict project with no providers permits nothing.
    6. **Providers.** Add a provider, then choose all models or an explicit allowlist, optionally a denylist, which keys may serve it, a weight, and any per-provider or per-model money.
    7. **MCP configurations.** Choose which tools the project may execute under **MCP servers**, and assign any **Virtual MCPs** it should reach.
    8. **Project budget** and **Rate limit.** Add one or more budget lines, each with an amount and a reset window, then optionally a **Maximum tokens** and **Maximum requests** limit. **Align to calendar cycle** moves every window on the project onto the calendar.
    9. **Accounting.** Choose **Both budgets**, **Project only** or **User only**, and a split of **No split** or **Equal**.

    <Frame>
      <img src="https://mintcdn.com/bifrost/_vR9dXnL03_QyG4k/media/ui-project-accounting.png?fit=max&auto=format&n=_vR9dXnL03_QyG4k&q=85&s=da304610f65815fd8d8f9da9c6f973bc" alt="Accounting mode and split policy selectors with explanatory copy beneath each" width="3492" height="2366" data-path="media/ui-project-accounting.png" />
    </Frame>

    Save with **Create Project**, or **Create & Add Members** when membership is explicit, which lands you on the new project's Members tab ready to add its roster.

    ### The project detail view

    A project's page has five tabs, in this order: **Overview**, **Budgets & limits**, **Members**, **Providers** and **MCPs**. Each of the last three carries a count, and the **Use project** button beside them shows the headers a caller sends to reach the project.

## Configuration (cont. 2)

    **Overview** opens with tiles for spend, tokens, requests, members, providers, MCP servers, the access rule, the accounting mode and when the project was created. A **Needs attention** card lists caps near or past their limit, and flags members left holding no slice of a cap under an equal split.

    <Frame>
      <img src="https://mintcdn.com/bifrost/_vR9dXnL03_QyG4k/media/ui-project-overview-tab.png?fit=max&auto=format&n=_vR9dXnL03_QyG4k&q=85&s=da12838200959a6eca8f15769346ceb5" alt="Project Overview tab with usage tiles and Needs attention card" width="3492" height="2366" data-path="media/ui-project-overview-tab.png" />
    </Frame>

    **Budgets & limits** is the full ladder: the project's own caps, then each provider, with models nested beneath. Every row shows what has been used, what is left and when it resets. Deployment-wide caps appear when they are close to refusing, tagged **Global**. Rows that are not charged under the current accounting mode are dimmed with a footnote saying so.

    <Frame>
      <img src="https://mintcdn.com/bifrost/_vR9dXnL03_QyG4k/media/ui-project-limits-tab.png?fit=max&auto=format&n=_vR9dXnL03_QyG4k&q=85&s=f7e525113ff9f4cb4e7c4879da9589d1" alt="Budgets and limits tab showing project, provider and model cap rungs with usage meters" width="3492" height="2366" data-path="media/ui-project-limits-tab.png" />
    </Frame>

    **Providers** and **MCPs** are read-only views of what the project allows: allowed and blocked models per provider with weights, and tools per server plus assigned virtual MCPs with their slug endpoints.

    ### Managing members

    **Members** lists the roster with each member's tightest cap for spend, tokens and requests. Open membership shows an explanation instead of a roster, since there is none.
