---
title: "Routing Rules: Configuration"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/routing-rules.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Routing Rules: Configuration."
relates_to: ["bifrost-providers-routing-rules", "bifrost-providers-routing-rules-3", "bifrost-providers-routing-rules-5"]
---

# Routing Rules

> Source: https://docs.getbifrost.ai/providers/routing-rules.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Routing Rules: Configuration.

## Configuration

<Tabs>
  <Tab title="Web UI">
    Access routing rules from the dashboard:

    **Routing Rules Dashboard**

    <Frame>
      <img src="https://mintcdn.com/bifrost/ySjp1xJ1-DemgZAC/media/ui-routing-rules-dashboard.png?fit=max&auto=format&n=ySjp1xJ1-DemgZAC&q=85&s=cee58d4a8fc1b1f51ad3bab726ce4a4f" alt="Routing Rules Dashboard" width="3492" height="2366" data-path="media/ui-routing-rules-dashboard.png" />
    </Frame>

    **Features:**

    * List all rules with scope, priority, and enabled status
    * Filter by scope or scope\_id
    * Create/Edit/Delete rules
    * View rule expressions and targets
    * Enable/disable rules without deletion
    * Drag to reorder priority

    **Create/Edit Rule Sheet**

    <Frame>
      <img src="https://mintcdn.com/bifrost/ySjp1xJ1-DemgZAC/media/ui-create-routing-rule.png?fit=max&auto=format&n=ySjp1xJ1-DemgZAC&q=85&s=364a0bfe77bbe5c833c378121485988f" alt="Create Routing Rule Dialog" width="3492" height="2366" data-path="media/ui-create-routing-rule.png" />
    </Frame>

    **Fields:**

    * **Name** (required): Unique rule identifier
    * **Description** (optional): Internal notes
    * **Enabled**: Toggle rule on/off
    * **Chain Rule**: When enabled, the routing engine re-evaluates all rules after this one matches, using the resolved provider/model as the new context. See [Rule Chaining](#rule-chaining).
    * **CEL Expression**: Visual or manual expression builder
    * **Targets** (required): One or more weighted routing targets - each has Provider (optional), Model (optional), API Key (optional, requires Provider to be set), and Weight (%). Weights must sum to 1. When multiple targets are defined, one is selected probabilistically at request time.
    * **Fallbacks** (optional): Array of fallback providers
    * **Scope**: Where rule applies (global, customer, team, virtual\_key)
    * **Scope ID**: Required if scope is not global
    * **Priority**: Lower = evaluated first (default: 0)

    ### Visual CEL Builder

## Configuration (cont. 1)

    The dashboard includes a visual query builder for CEL expressions:

    * **Condition Builder**: Select field, operator, value
    * **Logical Operators**: Combine conditions with AND/OR
    * **Manual Mode**: Switch to edit CEL directly
    * **Validation**: Real-time syntax validation
    * **Conversion**: Auto-converts visual rules to CEL
  </Tab>

  <Tab title="API">
    <Info>The `/api/routing/*` endpoints are available in **Bifrost v2.0.0 and above**. On earlier versions use the `/api/governance/*` paths.</Info>

    <Note>
      These endpoints moved to `/api/routing/*` when routing became its own plugin. The previous
      `/api/governance/*` paths still work and behave identically, so existing scripts keep
      running, but they are deprecated and new integrations should use the paths shown here.
    </Note>

    ### List Routing Rules

    ```bash theme={null}
    GET /api/routing/rules

    # Optional query parameters:
    ?scope=global&scope_id=<id>&from_memory=true
    ```

    **Response:**

    ```json theme={null}
    {
      "rules": [
        {
          "id": "rule-uuid-123",
          "name": "Premium Tier Route",
          "description": "Route premium users to fast provider",
          "enabled": true,
          "chain_rule": false,
          "cel_expression": "headers[\"x-tier\"] == \"premium\"",
          "targets": [
            { "provider": "openai", "model": "gpt-4o", "weight": 0.7 },
            { "provider": "azure",  "model": "gpt-4o", "weight": 0.3 }
          ],
          "fallbacks": ["groq/gpt-3.5-turbo"],
          "scope": "global",
          "scope_id": null,
          "priority": 10,
          "created_at": "2024-01-15T10:30:00Z",
          "updated_at": "2024-01-15T10:30:00Z"
        }
      ],
      "count": 1
    }
    ```

    ### Get Single Rule

    ```bash theme={null}
    GET /api/routing/rules/{rule_id}
    ```

    ### Create Rule
