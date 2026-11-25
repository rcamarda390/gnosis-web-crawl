---
title: "Access Profiles: Common scenarios"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/access-profiles.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Access Profiles: Common scenarios."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles-3.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles-5.md
---

# Access Profiles

> Source: https://docs.getbifrost.ai/enterprise/access-profiles.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access Profiles: Common scenarios.

## Common scenarios

Assume Priya is on the Platform team, which belongs to the customer Acme. Unless noted, Platform has the profile "Team Pool" and Acme has none.

| Situation | What Priya can use | What is charged |
| - | - | - |
| Priya holds no profile of her own | Whatever Team Pool allows | Team Pool only |
| Priya holds "Engineering" and it allows the model | Engineering + Team Pool | Engineering and Team Pool |
| Priya holds "Engineering" but it doesn't allow the model; Team Pool does | Engineering + Team Pool | Team Pool only. Engineering is not charged. |
| Priya holds "Engineering" and "Research"; both allow the model; Engineering is out of budget | Engineering + Research + Team Pool | Research and Team Pool. Bifrost switches to the personal profile that can still pay. |
| Every personal profile that allows the model is out of budget, but Team Pool has room | Engineering + Team Pool | Team Pool only |
| Team Pool is out of budget; Engineering has room | Engineering + Team Pool | Refused. Team Pool must be charged and can't be. |
| Priya is also on the Data team, which has its own profile | Everything allowed by all three | Her paying personal profile, Team Pool, and Data's profile |
| Acme also has a profile, "Acme Contract" | Everything allowed by all of them | Her paying personal profile, Team Pool, and Acme Contract |
| Priya reaches Acme through both Platform and a business unit | Same as above | Acme Contract is charged once, not twice |

> [!NOTE]
>
> Group profiles are about shared limits: "the Platform team can spend \$5,000 a month between them." Personal profiles are about
> individual limits: "each engineer can spend \$200 a month." A personal profile is not a hard cap when a group profile also allows
> the model: once it runs out, the group profile pays for the user's requests until the group's own limit is reached.

## When a request is refused

A refused request names the profile that ran out, not just the team. For example:

```text theme={null}
Budget exceeded: team_access_profile Team Pool budget exceeded: 5000.1200 >= 5000.0000 dollars
```

If several limits are out at once, the message names one of them. Check the user's Usage tab to see them all.

## Requests made with group-owned keys

A virtual key belongs to at most one owner: a user, a team, a business unit, or a customer. When a request uses a key owned by a team, business unit, or customer:

* The key is governed by its owner's profile, plus the profile of every customer above that owner.
* That profile is charged, and so is every customer profile above it.
* If the profile is detached and the keys are preserved, a key only reaches what a customer profile above its owner allows. With no customer profile above, it can't reach any model.

A key whose owner holds no profile (for example, a team key on a team that has no profile, or a key owned by a user who holds none) is governed by its own settings plus every group profile above it. All of them must have room for the request to go through.
