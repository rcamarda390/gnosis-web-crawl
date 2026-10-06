---
title: "Virtual Keys: Teams"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/virtual-keys.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Virtual Keys: Teams."
relates_to: ["bifrost-features-governance-virtual-keys", "bifrost-features-governance-virtual-keys-4", "bifrost-features-governance-virtual-keys-6"]
---

# Virtual Keys

> Source: https://docs.getbifrost.ai/features/governance/virtual-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Virtual Keys: Teams.

## Teams

Teams provide organizational grouping for virtual keys with department-level budget management. Teams can belong to one customer and have their own independent budget allocation.

**Key Features:**

* **Organizational Structure** - Group multiple virtual keys
* **Independent Budgets** - Department-level cost control (separate from customer budgets)
* **Customer Association** - Can belong to one customer (optional)
* **No Rate Limits** - Teams cannot have rate limits (VK-level only)

**Configuration**

<Tabs group="config-method">
  <Tab title="Web UI">
    1. Go to **Users & Groups** → **Teams**

    2. Click on **Add Team** button

           <img src="https://mintcdn.com/bifrost/haPSvjWru9cl-Jd-/media/ui-create-teams.png?fit=max&auto=format&n=haPSvjWru9cl-Jd-&q=85&s=bfab252f115619ed880893d0739169e7" alt="Team Creation" width="3492" height="2358" data-path="media/ui-create-teams.png" />

    Fill the form and click on **Create Team** button

    3. **Assign Virtual Keys to Team**
       * Go to **Virtual Keys** page
       * Edit the virtual key and assign it to the team
       * Click on **Save** button
  </Tab>

  <Tab title="API">
    **Create Team:**

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/governance/teams \
      -H "Content-Type: application/json" \
      -d '{
        "name": "Engineering Team",
        "customer_id": "customer-acme-corp",
        "budgets": [
          {
            "max_limit": 500.00,
            "reset_duration": "1M"
          }
        ]
      }'
    ```

    **Update Team:**

    ```bash theme={null}
    curl -X PUT http://localhost:8080/api/governance/teams/{team_id} \
      -H "Content-Type: application/json" \
      -d '{
        "name": "Updated Engineering Team",
        "budgets": [
          {
            "max_limit": 750.00,
            "reset_duration": "1M"
          }
        ]
      }'
    ```

    **Get Teams:**

## Teams (cont. 1)

    ```bash theme={null}
    # List all teams
    curl http://localhost:8080/api/governance/teams

    # Get specific team
    curl http://localhost:8080/api/governance/teams/{team_id}
    ```

    **Delete Team:**

    ```bash theme={null}
    curl -X DELETE http://localhost:8080/api/governance/teams/{team_id}
    ```
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "governance": {
        "teams": [
          {
            "id": "team-eng-001",
            "name": "Engineering Team",
            "customer_id": "customer-acme-corp"
          },
          {
            "id": "team-sales-001",
            "name": "Sales Team",
            "customer_id": "customer-acme-corp"
          }
        ],
        "budgets": [
          {
            "id": "budget-team-eng",
            "max_limit": 500.00,
            "reset_duration": "1M",
            "current_usage": 0.0,
            "last_reset": "2025-01-01T00:00:00Z",
            "team_id": "team-eng-001"
          },
          {
            "id": "budget-team-sales",
            "max_limit": 250.00,
            "reset_duration": "1M",
            "current_usage": 0.0,
            "last_reset": "2025-01-01T00:00:00Z",
            "team_id": "team-sales-001"
          }
        ]
      }
    }
    ```

    Team budgets are owned from the budget side: set `team_id` on each entry in `governance.budgets`. Do not add `budget_id` to a team. A team can own multiple budgets as long as their reset durations are unique.
  </Tab>
</Tabs>
