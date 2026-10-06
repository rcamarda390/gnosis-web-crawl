---
title: "Access Profiles"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/access-profiles.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Access Profiles."
relates_to: ["bifrost-enterprise-access-profiles-2"]
---

# Access Profiles

> Source: https://docs.getbifrost.ai/enterprise/access-profiles.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Access Profiles.

> Define reusable provider, model, budget, rate-limit, and MCP policies that auto-allocate virtual keys to users at scale.

## Overview

An **Access Profile** is a reusable policy template that describes what a user,team or business unit is allowed to do once they are granted access. When you assign a profile to an entity (directly or by attaching it to a role they hold), Bifrost Enterprise creates a per-user copy of the policy and automatically issues a virtual key for them. Every request made with that key is governed by the profile's provider list, model whitelist, budgets, rate limits, and MCP tool access. Because the profile is consulted on each request, editing it takes effect straight away - there is no need to reissue anyone's key. Users never need to be handed raw keys, and operators never need to write keys by hand.

A user can hold **several access profiles at once**. Together they decide what the user can reach, and one of them pays for each request - see [Multiple profiles per user](#multiple-profiles-per-user).

**Key benefits:**

* **Reusable policy** - Define a profile once (for example, "Engineering") and apply it to every user in a role.
* **Per-user enforcement** - Each user gets an independent copy with isolated budget and rate-limit counters.
* **Layered access** - A user can hold several profiles at once. What they can reach adds up, and if one profile's budget runs out another can cover their requests.
* **Role auto-assignment** - Attach profiles to a role and users gaining that role are provisioned automatically.
* **Safe propagation** - Edit the template, then push selected fields (budgets only, MCP only, and so on) to every user copy in one call.
* **Managed virtual keys** - Auto-issued keys are write-protected, so a user cannot weaken their own policy by editing the key directly.
* **Govern user-created keys** - Optionally bring every virtual key a member creates under the profile automatically, not just the auto-issued key.
* **Audit and versioning** - Every change to a profile is recorded with a full snapshot history.

## Overview (cont. 1)

<Info>
  For the full API contract (every endpoint, request and response shape, error codes), see the **Access Profiles** section of the [API
  Reference](/api-reference).
</Info>

<Note>We are also adding access-profile support for teams and business units in upcoming releases.</Note>

***

## Template, user copy, virtual key

```mermaid theme={null}
flowchart LR
    A[Access Profile<br/>template] -->|copy to user| B[User Access Profile<br/>per-user copy]
    B -->|materialize| C[Virtual Key<br/>auto-issued]
    D[Role attached<br/>as default] -->|on user role change| A
    E[Propagate] -->|sync selected fields| B
    B -->|regenerate| C
```

1. **Template** - The Access Profile is the policy you author. Each policy lives once in the workspace.
2. **How it is granted** - A user gets a profile in one of three ways: you attach it to them by hand, their role grants it, or their identity provider attributes match a mapping rule. Bifrost remembers which, so removing one grant never disturbs the others.
3. **User copy** - Bifrost copies the template to the user, with its own budget and rate-limit counters. Each user's usage is tracked separately, and a user can hold several profiles at once.
4. **Virtual key** - Bifrost issues a virtual key to the user. The key belongs to the user rather than to one profile, so it keeps working as their profiles change, and what it may do comes from whichever profiles they currently hold. It is locked against direct edits so the policy cannot be worked around.
5. **Per-model limits** - Per-model budgets set on the profile appear for each assigned user as their own read-only limit. See [Model Limits](/features/governance/model-limits#per-user-model-limits-enterprise).
