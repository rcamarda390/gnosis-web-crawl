---
title: "Alert Rules: Creating a rule (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/alerting/alert-rules.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Alert Rules: Creating a rule (cont. 1)."
relates_to: ["bifrost-enterprise-alerting-alert-rules", "bifrost-enterprise-alerting-alert-rules-2"]
---

# Alert Rules

> Source: https://docs.getbifrost.ai/enterprise/alerting/alert-rules.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Alert Rules: Creating a rule (cont. 1).

## Creating a rule (cont. 1)

    <Frame>
      <img src="https://mintcdn.com/bifrost/HslS6Gg1HF3v4n9-/media/alerting/alerting-create-rule-condition.png?fit=max&auto=format&n=HslS6Gg1HF3v4n9-&q=85&s=03a0feaebe61333a7a717aaacf5c518a" alt="Alert rule condition builder with AND/OR operators and Add Rule / Add Rule Group controls" width="3411" height="1951" data-path="media/alerting/alerting-create-rule-condition.png" />
    </Frame>

    6. Optionally set a **Cooldown**.
    7. Click **Create Rule**.
  </Tab>

  <Tab title="API">
    All endpoints are under `/api/alerting/`.

    | Method | Endpoint | Description |
    | - | - | - |
    | `GET` | `/rules` | List all rules. |
    | `GET` | `/rules/{id}` | Get a rule by ID. |
    | `POST` | `/rules` | Create a rule. |
    | `PUT` | `/rules/{id}` | Update a rule. |
    | `DELETE` | `/rules/{id}` | Delete a rule. |

    Creating a rule validates that the name is set, the scope type is valid, the scope ID is non-empty, the referenced scope entity exists, the CEL expression compiles to a boolean, and at least one channel is attached.

    ```bash theme={null}
    curl -X POST https://your-bifrost-gateway/api/alerting/rules \
      -H "Authorization: Bearer $API_KEY" \
      -H "Content-Type: application/json" \
      -d '{
        "name": "Budget at 80%",
        "scope_type": "virtual_key",
        "scope_id": "vk-123",
        "cel_expression": "budget_usage_percent >= 80.0",
        "channel_ids": ["slack-prod"],
        "cooldown_milliseconds": 300000
      }'
    ```

    To target a specific budget:

## Creating a rule (cont. 2)

    ```bash theme={null}
    curl -X POST https://your-bifrost-gateway/api/alerting/rules \
      -H "Authorization: Bearer $API_KEY" \
      -H "Content-Type: application/json" \
      -d '{
        "name": "Budget A at 90%",
        "scope_type": "virtual_key",
        "scope_id": "vk-123",
        "target_type": "budget",
        "target_id": "budget-a",
        "cel_expression": "budget_usage_percent >= 90.0",
        "channel_ids": ["slack-prod"],
        "cooldown_milliseconds": 300000
      }'
    ```
  </Tab>

  <Tab title="config.json">
    <span id="configjson" />

    Rules and channels can be declared statically in the `alerting` section of `config.json`. Changes are reconciled on gateway reload.

    ```json theme={null}
    {
      "alerting": {
        "rules": [
          {
            "id": "budget-80-percent",
            "name": "Budget at 80%",
            "description": "Alert when any budget exceeds 80%",
            "enabled": true,
            "scope_type": "virtual_key",
            "scope_id": "vk-123",
            "cel_expression": "budget_usage_percent >= 80.0",
            "channel_ids": ["slack-prod"],
            "cooldown_seconds": 300
          },
          {
            "id": "rate-limit-alert",
            "name": "Request rate limit at 80%",
            "enabled": true,
            "scope_type": "team",
            "scope_id": "team-456",
            "cel_expression": "rate_limit_request_usage_percent >= 80.0",
            "channel_ids": ["slack-prod", "generic-webhook"]
          },
          {
            "id": "specific-budget-alert",
            "name": "Budget A at 90%",
            "enabled": true,
            "scope_type": "virtual_key",
            "scope_id": "vk-123",
            "target_type": "budget",
            "target_id": "budget-a",
            "cel_expression": "budget_usage_percent >= 90.0",
            "channel_ids": ["pagerduty-critical"]
          }
        ]
      }
    }
    ```
  </Tab>
</Tabs>

***

## Next steps

<CardGroup cols={2}>
  <Card title="Alert Channels" icon="megaphone" href="/enterprise/alerting/alert-channels">
    Configure the destinations a rule notifies.
  </Card>

  <Card title="Alert History" icon="clock-rotate-left" href="/enterprise/alerting/alert-history">
    Review which rules fired and why.
  </Card>
</CardGroup>

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
