---
title: "Access Profiles: Declaring profiles in config.json and Helm"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/access-profiles.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Access Profiles: Declaring profiles in config.json and Helm."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles-8.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles-10.md
---

# Access Profiles

> Source: https://docs.getbifrost.ai/enterprise/access-profiles.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Access Profiles: Declaring profiles in config.json and Helm.

## Declaring profiles in config.json and Helm

Profiles are declared under access_profiles, and a team, business unit, or customer names the profile it holds with access_profile:

```json theme={null}
{
	"access_profiles": [
		{
			"name": "Engineering",
			"provider_configs": [{ "provider_name": "openai", "all_models_allowed": true }],
			"budgets": [{ "id": "budget-engineering", "max_limit": 5000, "reset_duration": "1M" }],
			"relay_configs": [
				{ "relay_name": "web-search", "routes": ["*"] },
				{ "relay_name": "translate", "routes": ["*"] }
			]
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
      relay_configs:
        - relay_name: web-search
          routes: ["*"]
        - relay_name: translate
          routes: ["*"]
  governance:
    teams:
      - id: team-platform
        name: Platform
        access_profile: Engineering
```

relay_configs lists the relays the profile allows and which of their routes; a profile still using the deprecated relay_grants keeps working and is not re-applied because of the new name. A profile that names a relay that does not exist is skipped as a whole, with a warning in the server log.

How the file is applied depends on your [source of truth](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-source-of-truth.md):

## Declaring profiles in config.json and Helm (cont. 1)

* Split mode (default) - The profile is attached when the entry is new or changes. Changes made in the dashboard are otherwise kept.
* config.json as source of truth - The file wins on every start. An entity entry without access_profile has its profile removed; its virtual keys are kept.

An entity that already holds the declared profile is not re-attached, so its usage is kept. Entries are skipped with a warning when the entity still has legacy budgets or a rate limit (migrate it in the dashboard first), or when the profile name is unknown.
