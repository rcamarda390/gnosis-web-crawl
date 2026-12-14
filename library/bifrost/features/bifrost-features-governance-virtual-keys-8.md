---
title: "Virtual Keys: Relay access (cont. 4)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/virtual-keys.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Virtual Keys: Relay access (cont. 4)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys-7.md
  - by-subject/bifrost/features/bifrost-features-governance-virtual-keys-9.md
---

# Virtual Keys

> Source: https://docs.getbifrost.ai/features/governance/virtual-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Virtual Keys: Relay access (cont. 4).

## Relay access (cont. 4)

Every call that reaches the API counts as one request against the rate limit, whether or not it is charged. Only [charged calls](by-subject/bifrost/relays/bifrost-relays-routes.md) add their [price](by-subject/bifrost/relays/bifrost-relays-pricing.md) to the budgets.

> [!NOTE]
>
> On Bifrost Enterprise, a key whose team, customer or user holds an [access profile](by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md) takes its relays from that profile, and the key's own relay_configs are not used. Grant the relay on the profile instead.

> [!WARNING]
>
> Relay calls use the same authentication as model calls. With client.enforce_auth_on_inference on, a call without a valid credential is refused. With it off, a call that sends no credential at all is forwarded without any access check. New deployments have it on by default; an existing deployment keeps its stored value, so check it before you expose a relay.

## Teams

Teams provide organizational grouping for virtual keys with department-level budget management. Teams can belong to one customer and have their own independent budget allocation.

Key Features:

* Organizational Structure - Group multiple virtual keys
* Independent Budgets - Department-level cost control (separate from customer budgets)
* Customer Association - Can belong to one customer (optional)
* Rate Limit - A team can have one rate limit of its own, checked alongside its keys' rate limits

Configuration

> [tab] Web UI
>
> 1. Go to Governance → Teams
>
> 2. Click on Add Team button
>
>    Team Creation
>
> Fill the form and click on Create Team button
>
> 3. Assign Virtual Keys to Team
>    * Go to Virtual Keys page
>    * Edit the virtual key and assign it to the team
>    * Click on Save button

> [tab] API
>
> Create Team:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/governance/teams \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "Engineering Team",
>     "customer_id": "customer-acme-corp",
>     "budgets": [
>       {
>         "max_limit": 500.00,
>         "reset_duration": "1M"
>       }
>     ]
>   }'
> ```
>
> Update Team:
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/governance/teams/{team_id} \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "Updated Engineering Team",
>     "budgets": [
>       {
>         "max_limit": 750.00,
>         "reset_duration": "1M"
>       }
>     ]
>   }'
> ```
>
> Get Teams:
>
> ```bash theme={null}
> # List all teams
> curl http://localhost:8080/api/governance/teams
>
> # Get specific team
> curl http://localhost:8080/api/governance/teams/{team_id}
> ```
>
> Delete Team:
>
> ```bash theme={null}
> curl -X DELETE http://localhost:8080/api/governance/teams/{team_id}
> ```

## Teams (cont. 1)

> [tab] config.json
>
> ```json theme={null}
> {
>   "governance": {
>     "teams": [
>       {
>         "id": "team-eng-001",
>         "name": "Engineering Team",
>         "customer_id": "customer-acme-corp"
>       },
>       {
>         "id": "team-sales-001",
>         "name": "Sales Team",
>         "customer_id": "customer-acme-corp"
>       }
>     ],
>     "budgets": [
>       {
>         "id": "budget-team-eng",
>         "max_limit": 500.00,
>         "reset_duration": "1M",
>         "current_usage": 0.0,
>         "last_reset": "2025-01-01T00:00:00Z",
>         "team_id": "team-eng-001"
>       },
>       {
>         "id": "budget-team-sales",
>         "max_limit": 250.00,
>         "reset_duration": "1M",
>         "current_usage": 0.0,
>         "last_reset": "2025-01-01T00:00:00Z",
>         "team_id": "team-sales-001"
>       }
>     ]
>   }
> }
> ```
>
> Team budgets are owned from the budget side: set team_id on each entry in governance.budgets. Do not add budget_id to a team. A team can own multiple budgets as long as their reset durations are unique.
