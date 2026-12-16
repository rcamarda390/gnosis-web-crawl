---
title: "Creating API Keys: Management API Endpoints"
category: api
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/api/procuring-api-keys.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai snapshot 2026-12-16"
task: "Use Creating API Keys: Management API Endpoints."
relates_to:
  - by-subject/bifrost/api/bifrost-api-procuring-api-keys.md
  - by-subject/bifrost/api/bifrost-api-procuring-api-keys-3.md
---

# Creating API Keys

> Source: https://docs.getbifrost.ai/api/procuring-api-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Creating API Keys: Management API Endpoints.

## Management API Endpoints

Use this bearer token for management API endpoints that configure or inspect Bifrost. The following endpoint patterns use management API authentication in the OpenAPI spec.

> [!NOTE]
>
> The /api/routing/* routes are available in Bifrost v2.0.0 and above. On earlier versions the routing endpoints live under /api/governance/*.

Governance resources moved under the /api/governance namespace. Both generations are listed: the canonical route is the one to build against, and the rows marked *deprecated aliases* are the pre-move paths, which still answer today and are scheduled for removal in the following major release. See the [v2.0.0 migration guide](by-subject/bifrost/migration-guides/bifrost-migration-guides-v2-0-0.md) for the full mapping.

## Management API Endpoints (cont. 1)

| Area | Endpoint patterns |
| - | - |
| Configuration | /api/config, /api/proxy-config, /api/pricing/force-sync |
| Providers and models | /api/providers, /api/providers/{provider}, /api/providers/{provider}/keys, /api/providers/{provider}/keys/{key_id}, /api/keys, /api/models, /api/models/base, /api/models/details, /api/models/parameters |
| Plugins | /api/plugins, /api/plugins/builtins, /api/plugins/{name} |
| Routing | /api/routing/rules, /api/routing/rules/{rule_id}, /api/routing/complexity-analyzer-config, /api/routing/complexity-analyzer-config/reset |
| Routing (deprecated aliases) | /api/governance/routing-rules, /api/governance/routing-rules/{rule_id}, /api/governance/complexity-analyzer-config, /api/governance/complexity-analyzer-config/reset (the paths these endpoints shipped under). Still served and still covered by the same scope as the canonical paths above, so an existing key keeps working; new integrations should use /api/routing. |
| Governance | /api/governance/virtual-keys, /api/governance/virtual-keys/{vk_id}, /api/governance/teams, /api/governance/teams/{team_id}, /api/governance/customers, /api/governance/customers/{customer_id}, /api/governance/budgets, /api/governance/rate-limits, /api/governance/model-configs, /api/governance/model-configs/{mc_id}, /api/governance/providers, /api/governance/providers/{provider_name}, /api/governance/pricing-overrides, /api/governance/pricing-overrides/{id} |
| Business units | /api/governance/business-units, /api/governance/business-units/{business_unit_id}, /api/governance/business-units/{business_unit_id}/teams, /api/governance/business-units/{business_unit_id}/teams/{team_id}, /api/governance/business-units/{business_unit_id}/customers, /api/governance/business-units/{business_unit_id}/customers/{customer_id}, /api/governance/business-units/{business_unit_id}/governance, /api/governance/customers/{customer_id}/business-units |

## Management API Endpoints (cont. 2)

| Area | Endpoint patterns |
| - | - |
| RBAC | /api/governance/rbac/roles, /api/governance/rbac/roles/{role_id}, /api/governance/rbac/roles/{role_id}/permissions, /api/governance/rbac/resources, /api/governance/rbac/operations, /api/governance/rbac/permissions |
| RBAC (deprecated aliases) | /api/roles, /api/roles/{role_id}, /api/roles/{role_id}/permissions, /api/resources, /api/operations, /api/permissions |
| Users and teams | /api/governance/users, /api/governance/users/{user_id}, /api/governance/users/{user_id}/role, /api/governance/users/{user_id}/teams, /api/governance/users/me/permissions, /api/governance/users/email/{email}, /api/governance/users/email/{email}/virtual-keys, /api/governance/users/{user_id}/virtual-keys, /api/governance/teams, /api/governance/teams/{team_id}, /api/governance/teams/{team_id}/members, /api/governance/teams/{team_id}/members/{user_id} |
| Users and teams (deprecated aliases) | /api/users, /api/users/{user_id}, /api/users/{user_id}/role, /api/users/{user_id}/teams, /api/users/me/permissions, /api/users/email/{email}, /api/users/email/{email}/virtual-keys, /api/users/{user_id}/virtual-keys, /api/teams, /api/teams/{team_id}, /api/teams/{team_id}/members, /api/teams/{team_id}/members/{user_id} |
