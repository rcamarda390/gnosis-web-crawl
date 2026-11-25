---
title: "Teams, Business Units & Customers: What every request is charged against"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/teams-business-units-customers.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Teams, Business Units & Customers: What every request is charged against."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-teams-business-units-customers.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-teams-business-units-customers-3.md
---

# Teams, Business Units & Customers

> Source: https://docs.getbifrost.ai/enterprise/teams-business-units-customers.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Teams, Business Units & Customers: What every request is charged against.

## What every request is charged against

A request goes through only if every budget and rate limit it is charged against has room. The full cost of the request is charged to each of them. Which budgets apply depends on the key or identity used.

### Requests made by a user

When a user calls Bifrost, with their own virtual key or signed in with their own identity, the request is charged against:

1. One of the user's own access profiles that allows the model, if they have one (see [who pays](by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md)).
2. Every team they belong to.
3. Every business unit they belong to.
4. Every customer above those teams and business units, each counted once even when reached more than one way.

Steps 2 to 4 apply whether the group uses an access profile or legacy limits, and whichever profile allowed the model.

When the user's own profile doesn't allow the model. If none of the user's own access profiles allows the model, but the access profile of a team, business unit, or customer they belong to does, the request still goes through. The user's own profiles are not charged. Only the usage of their teams, business units, and customers goes up, and if any of those has run out of budget or rate limit, the request is blocked.

> [!NOTE]
>
> A user on two teams is charged against both teams. If either team's budget is spent, the user is blocked until it resets or they
> leave that team.

### Requests made with a group-owned key

| Key owned by | Charged against |
| - | - |
| A team | The key's own limits (if it has no profile), the team, and every customer the team belongs to |
| A business unit | The key's own limits (if it has no profile), the business unit, and every customer it serves |
| A customer | The key's own limits (if it has no profile), and that customer only |

## Virtual key ownership

Every virtual key has at most one owner: a user, a team, a business unit, or a customer. A key with no owner isn't scoped to anyone, and under [Data Access Control](by-subject/bifrost/enterprise/bifrost-enterprise-data-access-control.md) only All data roles can see it. When a key has an owner, the owner decides:

* Who pays - see what every request is charged against.
* Which access profile governs it - a key owned by a group with a profile is locked to that profile.
* Who can see it - under [Data Access Control](by-subject/bifrost/enterprise/bifrost-enterprise-data-access-control.md), group members with the right scope can see the group's keys.

Choosing a team, business unit, or customer as a key's owner clears any other owner. A key owned by a group can't also be assigned to a user, and the reverse. To move an existing key under a group, open the group's Virtual Keys tab and use Assign Existing.
