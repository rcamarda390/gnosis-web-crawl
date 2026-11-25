---
title: "Access Profiles: Propagate changes"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/access-profiles.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Access Profiles: Propagate changes."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles-7.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles-9.md
---

# Access Profiles

> Source: https://docs.getbifrost.ai/enterprise/access-profiles.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access Profiles: Propagate changes.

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

Use "mode": "forever" (omitting cycles) to keep the override active until it is deleted. The response returns the persisted budget plus its effective_max_limit. For the equivalent on a standalone virtual key, see [Budget Overrides](https://docs.getbifrost.ai/features/governance/virtual-keys.md#budget-overrides).

## Edit, duplicate, delete

Access Profiles duplicate action

* Edit - Opens the form in edit mode.
* Duplicate - Opens the form pre-filled from the original.
* Delete - Refused while any user, team, business unit, or customer still holds the profile.

## Declaring profiles in config.json and Helm

Profiles are declared under access_profiles, and a team, business unit, or customer names the profile it holds with access_profile:

```json theme={null}
{
	"access_profiles": [
		{
			"name": "Engineering",
			"provider_configs": [{ "provider_name": "openai", "all_models_allowed": true }],
			"budgets": [{ "id": "budget-engineering", "max_limit": 5000, "reset_duration": "1M" }],
			"relay_grants": [{ "relay_name": "web-search" }, { "relay_name": "translate" }]
		}
	],
	"governance": {
		"teams": [{ "id": "team-platform", "name": "Platform", "access_profile": "Engineering" }],
		"business_units": [{ "id": "bu-emea", "name": "EMEA", "access_profile": "Engineering" }],
		"customers": [{ "id": "customer-acme", "name": "Acme Corp", "access_profile": "Engineering" }]
	}
}
```

In Helm, set the same fields under bifrost.accessProfiles and bifrost.governance.teams[].access_profile, .businessUnits[].access_profile, and .customers[].access_profile:

```yaml theme={null}
bifrost:
  accessProfiles:
    - name: Engineering
      provider_configs:
        - provider_name: openai
          all_models_allowed: true
      budgets:
        - id: budget-engineering
          max_limit: 5000
          reset_duration: 1M
      relay_grants:
        - relay_name: web-search
        - relay_name: translate
  governance:
    teams:
      - id: team-platform
        name: Platform
        access_profile: Engineering
```

relay_grants lists the relays the profile allows. A profile that names a relay that does not exist is skipped as a whole, with a warning in the server log.

How the file is applied depends on your [source of truth](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-source-of-truth.md):
