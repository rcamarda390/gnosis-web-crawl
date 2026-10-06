---
title: "Projects: MCP servers and virtual MCPs"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/projects.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Projects: MCP servers and virtual MCPs."
relates_to: ["bifrost-enterprise-projects", "bifrost-enterprise-projects-4", "bifrost-enterprise-projects-6"]
---

# Projects

> Source: https://docs.getbifrost.ai/enterprise/projects.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Projects: MCP servers and virtual MCPs.

## MCP servers and virtual MCPs

A project opens up MCP access two ways, and both only ever add: where they overlap, they union rather than cap.

**Per-client tool allowlists** name an MCP server and the tools a project may execute on it. `["*"]` allows every tool the server exposes, including ones added later; an empty list allows nothing and, importantly, still counts as the project having named that server, so a server the project deliberately closed off cannot be reopened by a default-allowed rule.

**Virtual MCPs** are assigned by reference. Assigning one also makes it addressable at its slug endpoint for that request, exactly as a direct assignment to a virtual key would.

Tool allowlists union within the project, and then compose with the caller's own MCP access through the project's access rule: `intersect` caps what the caller may execute while inside the project, `union` extends it.

***

## Budgets, limits and splits

A project's budgets and rate limits are ordinary governance rows. They share every mechanic described in [Budgets and Limits](/features/governance/budget-and-limits): reset durations, quarterly and fiscal windows, cluster-wide accounting and refusal behaviour. This section covers only what is specific to projects.

## Budget tiers

A project can hold money at three tiers, and a request is checked against all of the ones that apply to it:

* **The project's own budgets and rate limit.** Provider-agnostic: the same cap whichever provider serves the request.
* **Per-provider budgets and rate limits**, on a provider configuration.
* **Per-model budgets and rate limits**, on a model under a provider configuration.

Whichever cap binds first refuses the request, and the refusal names the tier that ran out rather than the project as a whole. A budget refusal is `402` with a top-level `type` of `budget_exceeded`; a rate-limit refusal is `429` as `rate_limited`, `token_limited` or `request_limited`. The type is a field beside `status_code` rather than inside `error`, which carries only the message. Rate limits are checked before budgets, so a caller who is both throttled and out of money gets the cheaper answer consistently.

## Splitting caps between members

`split_policy` decides whether the project's caps are shared as one pot or sliced per member.

* **`none`** (default) holds everyone together in the project's caps. Individual members can still be given their own caps by hand, from the Members tab.
* **`equal`** gives every member an equal slice of **every budget and rate limit the project holds, at every tier**, as a cap within it. The project's own money, each provider's, and each model's all divide by head count.

A member's slice is a **second cap, not a replacement**. The budget it slices still caps the whole, both are checked, and whichever binds first refuses. So six members sharing \$5,000 under an equal split are capped individually near \$833 and collectively at \$5,000.

Budgets divide exactly. Rate-limit token and request counts divide with whole numbers, so a small remainder can be left unallocated rather than handed to an arbitrary member. A rate limit too small to give every member a whole unit is refused rather than stored, so an equal split can never leave a member with a slice of zero: if a project's token limit will not divide by its roster, raise the limit or shrink the roster before the edit is accepted.

Adding or removing a member redivides every slice automatically. Under `equal` that work is queued and runs in the background, with progress reported in the dashboard; under `none` only the affected member's own caps change, and that happens immediately.

<Note>
  Redivision moves caps, never spend. Adding a seventh member to a \$5,000 project drops everyone's slice from about \$833 to about \$714, so a member who has already spent \$900 is refused until the window resets. Removing a member widens everyone else's slice the same way.
</Note>
