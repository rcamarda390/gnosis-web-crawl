---
title: "Teams, Business Units & Customers: Membership"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/teams-business-units-customers.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Teams, Business Units & Customers: Membership."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-teams-business-units-customers.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-teams-business-units-customers-2.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-teams-business-units-customers-4.md
---

# Teams, Business Units & Customers

> Source: https://docs.getbifrost.ai/enterprise/teams-business-units-customers.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Teams, Business Units & Customers: Membership.

## Membership

### Managing members

Under Governance in the sidebar:

* Teams - Click Create Team to add one. Open a team to see its Users, Virtual Keys, Usage, and Customers tabs. Use Add User and Add Customer to link them.
* Business Units - Click Create Business Unit. Open one to see its Users, Customers, Virtual Keys, and Usage tabs.
* Customers - Create a customer, then open it to see its Teams, Business Units, Virtual Keys, and Usage tabs.
* Users - A user's Customers tab is read-only and shows which team or business unit each customer comes through.
* Org Chart - Budgets and usage across business units, teams, and users on one page.

Every detail sheet also has an Activity tab and the Access Profile field.

### Manual and synced members

Each member is marked Manual (added by an admin) or Synced (from your identity provider):

* Synced members follow your IdP. They are added and removed as the user's groups and attributes change. See [How identity sync works](by-subject/bifrost/enterprise/bifrost-enterprise-how-identity-sync-works.md).
* Manual members stay until an admin removes them. If your IdP later grants the same membership, it takes it over and from then on follows the IdP.
* Customers are never synced from the IdP. Link teams and business units to customers in the dashboard or config.json.

Membership has no per-member roles. What a member can see and do comes from their [role](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md) and its [data access scope](by-subject/bifrost/enterprise/bifrost-enterprise-data-access-control.md).

## Deleting and renaming

| Deleting a | What happens |
| - | - |
| Team | Its memberships, customer links, access profile, budgets, rate limit, and alert rules are removed. Its keys are kept but no longer owned by the team. |
| Business unit | Its memberships, customer links, access profile, budget, rate limit, and alert rules are removed. Its keys are kept but no longer owned by it. |
| Customer | Its access profile, budgets, rate limit, and alert rules are removed. Its teams and business units are not deleted, only unlinked. Its keys are kept but no longer owned by it. |

Business unit names can't be changed, and team names are fixed in the dashboard. A team or business unit created from an IdP group follows that group's renames when it is mapped with a wildcard rule.

## Declaring the hierarchy in config.json and Helm

Customers, teams, and business units can be declared under governance, each optionally naming an access_profile:

```json theme={null}
{
	"governance": {
		"customers": [{ "id": "customer-acme", "name": "Acme Corp", "access_profile": "Acme Contract" }],
		"teams": [{ "id": "team-platform", "name": "Platform", "customer_id": "customer-acme", "access_profile": "Platform Pool" }],
		"business_units": [{ "id": "bu-emea", "name": "EMEA", "access_profile": "EMEA Pool" }]
	}
}
```

* A team's customer_id links it to one customer. Link additional customers, and link business units to customers, from the dashboard.
* Memberships are not declared in config.json. They come from the dashboard, the API, or your identity provider.
* Virtual keys name their owner with team_id, business_unit_id, or customer_id (only one).

See [config.json governance](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-governance.md) and [Helm governance](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-governance.md) for the full field list.
