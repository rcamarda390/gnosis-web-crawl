---
title: "Virtual Keys: Customers"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/virtual-keys.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Virtual Keys: Customers."
relates_to: ["bifrost-features-governance-virtual-keys", "bifrost-features-governance-virtual-keys-5", "bifrost-features-governance-virtual-keys-7"]
---

# Virtual Keys

> Source: https://docs.getbifrost.ai/features/governance/virtual-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Virtual Keys: Customers.

## Customers

Customers represent the highest level in the governance hierarchy, typically corresponding to organizations or major business units. They provide top-level budget control and organizational structure.

**Key Features:**

* **Top-Level Organization** - Highest hierarchy level
* **Independent Budgets** - Organization-wide cost control (separate from team/VK budgets)
* **Team Management** - Contains multiple teams and direct VKs
* **No Rate Limits** - Customers cannot have rate limits (VK-level only)

**Configuration**

<Tabs group="config-method">
  <Tab title="Web UI">
    1. Go to **Users & Groups** → **Customers**

    2. Click on **Add Customer** button

           <img src="https://mintcdn.com/bifrost/haPSvjWru9cl-Jd-/media/ui-create-customer.png?fit=max&auto=format&n=haPSvjWru9cl-Jd-&q=85&s=3f9f9f449a9917f4a00b2137dc47d90f" alt="Customer Creation" width="3492" height="2358" data-path="media/ui-create-customer.png" />

    Fill the form and click on **Create Customer** button

    3. **Assign Teams to Customer**
       * Go to **Teams** page
       * Edit the team and assign it to the customer
       * Click on **Save** button

    4. **Assign Virtual Keys to Customer**
       * Go to **Virtual Keys** page
       * Edit the virtual key and assign it to the customer
       * Click on **Save** button
  </Tab>

  <Tab title="API">
    **Create Customer:**

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/governance/customers \
      -H "Content-Type: application/json" \
      -d '{
        "name": "Acme Corporation",
        "budget": {
          "max_limit": 2000.00,
          "reset_duration": "1M"
        }
      }'
    ```

    **Update Customer:**

## Customers (cont. 1)

    ```bash theme={null}
    curl -X PUT http://localhost:8080/api/governance/customers/{customer_id} \
      -H "Content-Type: application/json" \
      -d '{
        "name": "Acme Corp (Updated)",
        "budget": {
          "max_limit": 2500.00,
          "reset_duration": "1M"
        }
      }'
    ```

    **Get Customers:**

    ```bash theme={null}
    # List all customers
    curl http://localhost:8080/api/governance/customers

    # Get specific customer
    curl http://localhost:8080/api/governance/customers/{customer_id}
    ```

    **Delete Customer:**

    ```bash theme={null}
    curl -X DELETE http://localhost:8080/api/governance/customers/{customer_id}
    ```
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "governance": {
        "customers": [
          {
            "id": "customer-acme-corp",
            "name": "Acme Corporation",
            "budget_id": "budget-customer-acme"
          },
          {
            "id": "customer-beta-inc",
            "name": "Beta Inc",
            "budget_id": "budget-customer-beta"
          }
        ],
        "budgets": [
          {
            "id": "budget-customer-acme",
            "max_limit": 2000.00,
            "reset_duration": "1M",
            "current_usage": 0.0,
            "last_reset": "2025-01-01T00:00:00Z"
          },
          {
            "id": "budget-customer-beta",
            "max_limit": 1500.00,
            "reset_duration": "1M",
            "current_usage": 0.0,
            "last_reset": "2025-01-01T00:00:00Z"
          }
        ]
      }
    }
    ```
  </Tab>
</Tabs>

## Features

* **[Budget and Limits](./budget-and-limits)** - Enterprise-grade budget management and cost control and rate limiting using virtual keys
* **[Routing](./routing)** - Route requests to the appropriate providers/models and restrict api keys using virtual keys
* **[MCP Tool Filtering](./mcp-tools)** - Manage MCP clients/tools for virtual keys
