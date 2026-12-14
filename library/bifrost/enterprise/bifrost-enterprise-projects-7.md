---
title: "Projects: Configuration"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/projects.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Projects: Configuration."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects-6.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects-8.md
---

# Projects

> Source: https://docs.getbifrost.ai/enterprise/projects.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Projects: Configuration.

## Configuration

> [tab] Web UI
>
> Navigate to Governance -> Projects in the Bifrost dashboard.
>
> The list shows every project you can see, with its providers, the budget closest to its cap, its access rule, its accounting mode, its member count, expiry and whether it is enabled. The Budget column shows the tightest cap across every tier, so a project whose per-model budget is nearly spent reads as nearly spent even when its overall budget is untouched.
>
> Projects list page with provider chips, budget meters, access rule and member count columns
>
> ### Creating a project
>
> Click Create Project.
>
> 1. Name and description. The name is globally unique and is what x-bf-project-name refers to, so pick something callers can type.
> 2. Enabled. On by default. A disabled project refuses every request that names it.
> 3. Expires. Optional, with 7 days, 30 days, 90 days and 1 year presets or an explicit date. An expired project refuses every request that names it.
> 4. Access. Who may use the project: Explicit to admit only a roster you manage, Open to admit every authenticated caller.
>
> Create Project sheet showing name, description, enabled toggle, expiry presets and membership mode
>
> 5. Access rule. Choose Restrict or Extend. The card explains the consequence of each, including that a Restrict project with no providers permits nothing.
> 6. Providers. Add a provider, then choose all models or an explicit allowlist, optionally a denylist, which keys may serve it, a weight, and any per-provider or per-model money.
> 7. MCP configurations. Choose which tools the project may execute under MCP servers, and assign any Virtual MCPs it should reach.
> 8. Relay access. Under Relays, pick each [relay](by-subject/bifrost/relays/bifrost-relays-overview.md) the project may call, and keep All routes or pick its routes. See Relays.

## Configuration (cont. 1)

> 9. Project budget and Rate limit. Add one or more budget lines, each with an amount and a reset window, then optionally a Maximum tokens and Maximum requests limit. Align to calendar cycle moves every window on the project onto the calendar.
> 10. Content logging. Leave Inherit from virtual key, or choose Off for this project or On for this project to override the caller's key. See Content logging.
> 11. Accounting. Choose Both budgets, Project only or User only, and a split of No split or Equal.
>
> Accounting mode and split policy selectors with explanatory copy beneath each
>
> Save with Create Project, or Create & Add Members when membership is explicit, which lands you on the new project's Members tab ready to add its roster.
>
> ### The project detail view
>
> A project's page has seven tabs, in this order: Overview, Budgets & limits, Members, Providers, MCPs, Agents and Relays. Each of the last five carries a count, and the Use project button beside them shows the headers a caller sends to reach the project.
>
> Overview opens with tiles for spend, tokens, requests, members, providers, MCP servers, the access rule, the accounting mode and when the project was created. A Needs attention card lists caps near or past their limit, and flags members left holding no slice of a cap under an equal split.
>
> Project Overview tab with usage tiles and Needs attention card
>
> Budgets & limits is the full ladder: the project's own caps, then each provider, with models nested beneath. Every row shows what has been used, what is left and when it resets. Deployment-wide caps appear when they are close to refusing, tagged Global. Rows that are not charged under the current accounting mode are dimmed with a footnote saying so.
>
> Budgets and limits tab showing project, provider and model cap rungs with usage meters
>
