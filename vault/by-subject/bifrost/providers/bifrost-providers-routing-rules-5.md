---
title: "Routing Rules: Configuration (cont. 2)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/routing-rules.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Routing Rules: Configuration (cont. 2)."
relates_to: ["bifrost-providers-routing-rules", "bifrost-providers-routing-rules-4", "bifrost-providers-routing-rules-6"]
---

# Routing Rules

> Source: https://docs.getbifrost.ai/providers/routing-rules.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Routing Rules: Configuration (cont. 2).

## Configuration (cont. 2)

    ```bash theme={null}
    POST /api/routing/rules

    Content-Type: application/json
    ```

    **Request Body:**

    ```json theme={null}
    {
      "name": "Budget Overflow Route",
      "description": "When budget is high, route to cheaper provider",
      "enabled": true,
      "cel_expression": "budget_used > 85",
      "targets": [
        { "provider": "groq", "weight": 1 }
      ],
      "fallbacks": ["openai/gpt-4o"],
      "scope": "team",
      "scope_id": "team-uuid-456",
      "priority": 5
    }
    ```

    **Response:** `201 Created`

    ```json theme={null}
    {
      "message": "Routing rule created successfully",
      "rule": { /* rule object */ }
    }
    ```

    ### Update Rule

    ```bash theme={null}
    PUT /api/routing/rules/{rule_id}

    Content-Type: application/json
    ```

    **Request Body (all fields optional):**

    ```json theme={null}
    {
      "name": "Updated Rule Name",
      "enabled": false,
      "cel_expression": "budget_used > 90",
      "priority": 20
    }
    ```

    ### Delete Rule

    ```bash theme={null}
    DELETE /api/routing/rules/{rule_id}
    ```

    **Response:** `200 OK`

    ```json theme={null}
    {
      "message": "Routing rule deleted successfully"
    }
    ```
  </Tab>

  <Tab title="config.json">
    Define routing rules in your `config.json` file under the governance configuration:

    **Structure:**

## Configuration (cont. 3)

    ```json theme={null}
    {
      "governance": {
        "routing_rules": [
          {
            "id": "rule-uuid-123",
            "name": "Premium Tier Route",
            "description": "Route premium users to fast provider",
            "enabled": true,
            "cel_expression": "headers[\"x-tier\"] == \"premium\"",
            "targets": [
              { "provider": "openai", "model": "gpt-4o", "weight": 0.7 },
              { "provider": "azure",  "model": "gpt-4o", "weight": 0.3 }
            ],
            "fallbacks": ["groq/gpt-3.5-turbo"],
            "scope": "global",
            "scope_id": null,
            "priority": 10
          },
          {
            "id": "rule-uuid-456",
            "name": "Budget Overflow Route",
            "description": "Route to cheaper provider when budget is high",
            "enabled": true,
            "cel_expression": "budget_used > 85",
            "targets": [
              { "provider": "groq", "model": "llama-2-70b", "weight": 1 }
            ],
            "fallbacks": [],
            "scope": "team",
            "scope_id": "team-ml-ops",
            "priority": 5
          }
        ]
      }
    }
    ```

    **Fields:**
