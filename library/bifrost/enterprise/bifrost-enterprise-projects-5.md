---
title: "Projects: MCP servers and virtual MCPs"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/projects.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Projects: MCP servers and virtual MCPs."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects-4.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects-6.md
---

# Projects

> Source: https://docs.getbifrost.ai/enterprise/projects.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Projects: MCP servers and virtual MCPs.

## MCP servers and virtual MCPs

A project opens up MCP access two ways, and both only ever add: where they overlap, they union rather than cap.

Per-client tool allowlists name an MCP server and the tools a project may execute on it. ["*"] allows every tool the server exposes, including ones added later; an empty list allows nothing and, importantly, still counts as the project having named that server, so a server the project deliberately closed off cannot be reopened by a default-allowed rule.

Virtual MCPs are assigned by reference. Assigning one also makes it addressable at its slug endpoint for that request, exactly as a direct assignment to a virtual key would.

Tool allowlists union within the project, and then compose with the caller's own MCP access through the project's access rule: intersect caps what the caller may execute while inside the project, union extends it.

## Relays

A project can grant [relays](by-subject/bifrost/relays/bifrost-relays-overview.md), one by one, on all of their routes or only some (see [route IDs](by-subject/bifrost/relays/bifrost-relays-routes.md)). A project with no relays grants none. Over the API and in config.json, set them with relay_configs, which works as on a [virtual key](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md); the deprecated relay_grants still grants each named relay on every route and is ignored when relay_configs is set. The grants compose with the caller's own relay access through the project's access rule, the same way MCP access does. A refused call names the project, for example Relay 'web-search' is not allowed for project 'q3-research'.

Where a relay call's cost lands follows the project's accounting mode: the project's budgets, the caller's, or both. The project's detail view lists its relays on the Relays tab.

## Budgets, limits and splits

A project's budgets and rate limits are ordinary governance rows. They share every mechanic described in [Budgets and Limits](by-subject/bifrost/features/bifrost-features-governance-budget-and-limits.md): reset durations, quarterly and fiscal windows, cluster-wide accounting and refusal behaviour. This section covers only what is specific to projects.

## Budget tiers

A project can hold money at three tiers, and a request is checked against all of the ones that apply to it:

* The project's own budgets and rate limit. Provider-agnostic: the same cap whichever provider serves the request.
* Per-provider budgets and rate limits, on a provider configuration.
* Per-model budgets and rate limits, on a model under a provider configuration.

Whichever cap binds first refuses the request, and the refusal names the tier that ran out rather than the project as a whole. A budget refusal is 402 with a top-level type of budget_exceeded; a rate-limit refusal is 429 as rate_limited, token_limited or request_limited. The type is a field beside status_code rather than inside error, which carries only the message. Rate limits are checked before budgets, so a caller who is both throttled and out of money gets the cheaper answer consistently.
