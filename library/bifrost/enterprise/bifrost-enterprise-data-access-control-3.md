---
title: "Data Access Control (DAC): Viewing vs changing data"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/data-access-control.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Data Access Control (DAC): Viewing vs changing data."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-data-access-control.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-data-access-control-2.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-data-access-control-4.md
---

# Data Access Control (DAC)

> Source: https://docs.getbifrost.ai/enterprise/data-access-control.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Data Access Control (DAC): Viewing vs changing data.

## Viewing vs changing data

DAC limits what a person can see. Their role's permissions decide whether they can change it. A change has to pass both:

* Editing or deleting works only on records the person can see. Anything outside their scope behaves as if it doesn't exist.
* Creating a virtual key for a team, business unit, or customer requires that the person can see it. A business-unit-data user with permission to create keys can create keys for their own business units, not for others.
* Adding people to a team or business unit requires that both the group and the person being added are visible. A business-unit-scoped admin can add people they can already see, but can't pull in anyone from outside their scope.
* Replacing a user's teams leaves alone any memberships in teams the editor can't see.

> [!WARNING]
>
> Permissions to create or edit roles and to assign roles to users are effectively admin powers. A person who can create roles can
> create one with wider visibility than their own and give it to themselves. Grant RBAC and Users permissions only to administrators.

## API calls and virtual keys

Requests made without a dashboard session are scoped by the credential that makes them:

| Credential | Scoped as |
| - | - |
| A user's virtual key | The user it is assigned to, using that user's role. If it is assigned to nobody, the person who created it. |
| A team-owned key | Team data over that team |
| A business-unit-owned key | Business unit data over that business unit |
| A customer-owned key | Customer data over that customer |
| A key with no owner | Not scoped |
| API key | The user who owns it |
| User token (JWT) | The user it identifies |

So a script using a team-data user's credentials can't read another team's prompts or logs, just like that user in the dashboard.

### Fail-closed defaults

* Invalid scope values are rejected at the API, and a config.json role with one is skipped with a warning.
* A user with no resolved team list under team-data sees an empty result set rather than falling back to all data.
* Background jobs and migration runners have no user identity attached. They run unscoped because there is no principal to filter by.

## Configuring scope on a role (Web UI)

1. Navigate to Governance → Roles & Permissions.
2. The Data Access column shows each role's scope, plus a badge when the role has per-resource overrides. Click it, or open the role, and go to the Data Access tab.

Data Access tab on a role, showing the default scope and per-entity overrides

3. Under Default for all entities, choose the scope.
4. Under Per-entity overrides, optionally set a different scope for specific kinds of data.
5. Save.

To make customer data meaningful, link teams and business units to their customers. Open a team or business unit and use its Customers tab. See [Teams, Business Units & Customers](by-subject/bifrost/enterprise/bifrost-enterprise-teams-business-units-customers.md).

### config.json and Helm

Set the scope with dac and the overrides with entity_dac on each role:

```json theme={null}
{
	"governance": {
		"roles": [
			{
				"name": "Account Manager",
				"dac": "customer-data",
				"entity_dac": { "PromptRepository": "all-data" }
			}
		]
	}
}
```

Values are own-data, team-data, business-unit-data, customer-data, and all-data. entity_dac is keyed by resource name: Logs, MCPLogs, AuditLogs, VirtualKeys, Users, Teams, Customers, BusinessUnits, RBAC, APIKeys, AccessProfiles, PromptRepository, RoutingRules, Routers, GuardrailsConfig, MCPGateway, AgentGateway, AgentLogs, RelayLogs, VirtualMCPs, and Projects. A role with an invalid value is skipped with a warning. In Helm, use bifrost.governance.roles[].dac and .entity_dac.
