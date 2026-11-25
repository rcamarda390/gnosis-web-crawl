---
title: "Access Profiles"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/access-profiles.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Access Profiles."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles-2.md
---

# Access Profiles

> Source: https://docs.getbifrost.ai/enterprise/access-profiles.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access Profiles.

> Define reusable provider, model, budget, rate-limit, and MCP policies once, then apply them to users, roles, teams, business units, and customers.

## Overview

An Access Profile is a reusable policy: which providers and models can be used, how much can be spent, how fast requests can be made, and which MCP tools are available. You write the policy once and apply it wherever you need it: to a person, to everyone in a role, or to a whole team, business unit, or customer.

Bifrost enforces the profile on every request. Editing a profile and propagating the change takes effect straight away; nobody needs a new key.

Key benefits:

* Reusable policy - Define a profile once (for example, "Engineering") and apply it to every user in a role, or to a whole team, business unit, or customer.
* Per-user enforcement - Each user gets an independent copy with isolated budget and rate-limit counters.
* Shared group budgets - Attached to a team, business unit, or customer, a profile becomes one shared budget for everyone under it, charged alongside each member's own profile.
* Layered access - A user can hold several profiles at once. What they can reach adds up, and if one profile's budget runs out another can cover their requests.
* Role auto-assignment - Attach profiles to a role and users gaining that role are provisioned automatically.
* Safe propagation - Edit the template, then push selected fields (budgets only, MCP only, and so on) to every user and group holding it in one call.
* Locked virtual keys - A key whose owner holds a profile is write-protected, so a user cannot weaken their own policy by editing the key directly.
* Govern user-created keys - Remove the Create Standalone permission from a role and every virtual key its members create is owned by them and governed by their profiles, not just the auto-issued key. Members who hold no profile still get keys with no profile governing them.
* Audit and versioning - Every change to a profile is recorded with a full snapshot history.

## Overview (cont. 1)

> [!NOTE]
>
> For the full API contract (every endpoint, request and response shape, error codes), see the Access Profiles section of the [API
> Reference](https://docs.getbifrost.ai/api-reference/access-profiles/list-access-profiles.md).

## Where a profile can be applied

A profile can be applied to two kinds of holder, and they behave differently:

| Applied to | How it is applied | What the holder gets |
| - | - | - |
| A user | By hand, through their role, or from an identity-provider attribute | Their own copy of the profile: their own budget, their own rate limit, their own per-model limits. Bifrost also issues them a virtual key if they don't have one. |
| A team, business unit, or customer | From the Dashboard, or config.json | One shared copy for the whole group. Everyone and every key under the entity draws from the same budget. No per-member copies and no new keys are created. |

The same profile can be applied both ways at once. If "Engineering" is on the Engineer role and on the Platform team, every engineer gets their own Engineering budget, and the Platform team also has one Engineering budget that all its members share. These are two separate budgets, each with its own limit and counter, but they are not alternatives: an engineer on Platform is charged against both on every request, so their spending counts toward their own Engineering budget and toward Platform's shared one. See who pays for the full rules.

```mermaid theme={null}
flowchart TD
    P[Access Profile<br/>Engineering]
    P -->|assigned to a user, role,<br/>or IdP attribute| U[Per-user copy<br/>one budget per person]
    P -->|attached to a team,<br/>business unit, or customer| E[Shared copy<br/>one budget per group]
    U --> K[User's virtual key]
    E --> G[All members and all<br/>keys owned by the group]
```
