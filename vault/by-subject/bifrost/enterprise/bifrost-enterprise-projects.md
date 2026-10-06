---
title: "Projects"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/projects.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Projects."
relates_to: ["bifrost-enterprise-projects-2"]
---

# Projects

> Source: https://docs.getbifrost.ai/enterprise/projects.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Projects.

> Scope a request to a piece of work with its own access, its own budget, and its own line in every report, chosen per request by the caller.

## Overview

Bifrost Enterprise already answers **who is calling**. Virtual keys, teams, customers, business units and access profiles are all attributes of the caller (a User or a Virtual Key): they are fixed the moment a request authenticates, and spend flows up one ownership tree.

A **project** answers a different question: **what is this call for?**

A project is a per-request access gate and accounting scope, activated by a header. It sits deliberately outside the ownership hierarchy. A caller keeps their own identity and their own access; naming a project re-shapes what that one request may reach and where its spend lands.

A project never authenticates anything. It is not a credential, and it does not replace the caller. It composes with an already-authenticated principal, which is what keeps it orthogonal to everything else on this page.

**Key benefits:**

* **Chosen per request.** The same person, with the same key, can bill one call to an evaluation and the next to production support.
* **One shared pot, with per-member slices.** A project holds a single budget that everyone draws from, and can cap each member's share of it at the same time.
* **Can widen access, not only narrow it.** A project can add providers, models and MCP tools on top of what the caller already holds, for the duration of that request only.
* **Can pay instead of the caller.** Spend can be taken off the caller's key, profile, team and customer limits entirely.
* **A first-class reporting dimension.** Every log row, span, metric and warehouse export carries the project, so "what did this initiative cost" is a query rather than an inference.

A project carries three parts, and nothing obliges it to use all three: an optional **access** rule composed into the request, an optional **ledger** of budgets and rate limits, and an **attribution** dimension that is always on. Switching different parts on gives the three shapes this page returns to throughout:

## Overview (cont. 1)

| Shape | Access rule | What it does |
| - | - | - |
| **Restrict** | `intersect` | Narrows a broadly-privileged caller while they work inside the project |
| **Extend** | `union` | Adds access the caller does not personally hold, paid for by the project |
| **Cost center** | either, with no provider or MCP config | Leaves access untouched and only attributes and caps spend |

<Info>
  To create your first project, skip to [Configuration](#configuration). The sections in between explain the fields that walkthrough asks you to fill in.
</Info>

***

## When to use a project

Every other governance entity describes a person or a credential. A project describes work. That gives a single decision rule:

> Ask whether the access should apply to **every request this person makes, for as long as they hold it**. If yes, it is an [Access Profile](/enterprise/access-profiles). If it should apply **only while they are doing a particular piece of work, and that work has its own budget**, it is a project.

So "contractors get `gpt-4o-mini` only, with \$50 a month" is an access profile and should stay one. "This proof of concept agent can spend a max of \$5,000 USD and these six people can work on it" is a project.
