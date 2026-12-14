---
title: "Access Profiles: Migrate legacy budgets to a profile"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/access-profiles.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Access Profiles: Migrate legacy budgets to a profile."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles-7.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles-9.md
---

# Access Profiles

> Source: https://docs.getbifrost.ai/enterprise/access-profiles.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Access Profiles: Migrate legacy budgets to a profile.

## Migrate legacy budgets to a profile

Teams, business units, and customers created before access profiles may have budgets and a rate limit of their own. Migrate to access profile opens a wizard that moves the entity onto a profile:

* Choose which providers the profile allows: All providers, Specific providers, or none.
* Budgets with a matching reset window carry their current spend across, so nobody's month restarts at zero.
* Anything that can't carry across is listed before you confirm.

## See what a user is charged

Open a user and go to the Usage tab. Team, Business Unit and Customer Limits lists every group profile and legacy group limit their requests are charged against, alongside their own profiles.

## Propagate changes

When you edit a profile, Save changes only the profile itself. Save and Propagate also pushes the change to everyone holding it. Choose which fields to push:

Access Profiles save and propagate dialog

Provider Configurations, Budgets, Rate Limit, Virtual MCPs, MCP Servers, MCP Tool Overrides. Click Propagate. The result reports how many users were updated, failed, or skipped. Teams, business units, and customers holding the profile are always updated too.

Propagation preserves usage by default: where reset durations match, accumulated spend and request counts carry over.

## Extend a budget for one user or one group

Profile budgets apply uniformly. To make an exception, add a budget override. It adds to the limit and leaves the base limit, current usage, and reset schedule untouched:

```text theme={null}
Effective limit = Base budget + Override amount
```

Choose for a number of reset cycles (the current cycle counts as the first) or until removed. Overrides propagate cluster-wide and survive profile cloning and propagation, and setting one requires the AccessProfiles.Update permission. Programmatically:

```bash theme={null}
# Add or replace an override
curl -X PUT "$BIFROST_URL/api/users/$USER_ID/access-profiles/$PROFILE_ID/budgets/$BUDGET_ID/override" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"amount": 100, "mode": "cycles", "cycles": 2}'

# Remove it
curl -X DELETE "$BIFROST_URL/api/users/$USER_ID/access-profiles/$PROFILE_ID/budgets/$BUDGET_ID/override" \
  -H "Authorization: Bearer $TOKEN"
```

Use "mode": "forever" (omitting cycles) to keep the override active until it is deleted. The response returns the persisted budget plus its effective_max_limit. For the equivalent on a standalone virtual key, see [Budget Overrides](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md).

## Edit, duplicate, delete

Access Profiles duplicate action

* Edit - Opens the form in edit mode.
* Duplicate - Opens the form pre-filled from the original.
* Delete - Refused while any user, team, business unit, or customer still holds the profile.
