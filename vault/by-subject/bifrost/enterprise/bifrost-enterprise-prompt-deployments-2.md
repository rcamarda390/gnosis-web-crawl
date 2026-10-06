---
title: "Prompt Deployments: Creating a deployment"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/prompt-deployments.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Prompt Deployments: Creating a deployment."
relates_to: ["bifrost-enterprise-prompt-deployments", "bifrost-enterprise-prompt-deployments-3"]
---

# Prompt Deployments

> Source: https://docs.getbifrost.ai/enterprise/prompt-deployments.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Prompt Deployments: Creating a deployment.

## Creating a deployment

<Tabs group="config-method">
  <Tab title="Web UI">
    1. Open the **Prompt Repository** and select the prompt you want to route. Deployments are scoped to one prompt, so the panel is empty until a prompt is open.
    2. In the right-hand settings panel, expand the **Deployments** section.
    3. Click **Add** to open the deployment sheet.
    4. Enter a **Name** (required, and unique across all prompts) and an optional **Description**.
    5. Under **Matching Rules**, build the condition that selects this deployment with **Add Rule** and **Add Rule Group**, combining clauses with **AND** or **OR**. The **CEL Expression Preview** below the builder shows the expression that will actually be saved. Leave the builder empty to match every request for this prompt.
    6. Under **Traffic distribution**, click **Add version** for each version you want in the split, pick the version number, and drag the grip handles on the bar to set percentages. The total must be exactly **100%**, and a version can appear only once.
    7. Click **Create**.

           <img src="https://mintcdn.com/bifrost/4H4-HUodq1EkSW4A/media/ui-prompt-deployments-sheet.png?fit=max&auto=format&n=4H4-HUodq1EkSW4A&q=85&s=12ebd1452e9e43421b70de94cff96b3d" alt="Create Deployment sheet with matching rules and traffic distribution" width="1484" height="1892" data-path="media/ui-prompt-deployments-sheet.png" />

    Existing deployments are listed in the panel with their traffic bar; expand a row to see its full expression, or use the pencil and trash icons to edit or delete it.
  </Tab>

  <Tab title="API">
    **Create a deployment:**

## Creating a deployment (cont. 1)

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/prompt-repo/deployments \
      -H "Content-Type: application/json" \
      -d '{
        "prompt_id": "9f1c1b6e-1f2a-4a1e-9a77-2b6b5e0f4d21",
        "name": "gpt-4o canary",
        "description": "Send 10% of gpt-4o chat traffic to v3",
        "cel_expression": "model == \"gpt-4o\" && request_type == \"chat_completion\"",
        "traffic_distribution": [
          { "version": "2", "percentage": 90 },
          { "version": "3", "percentage": 10 }
        ]
      }'
    ```

    **Response (`201 Created`):**

    ```json theme={null}
    {
      "id": "1f7a5c2c-9d1b-4f0e-b3a4-7c6a2f9e8d10",
      "prompt_id": "9f1c1b6e-1f2a-4a1e-9a77-2b6b5e0f4d21",
      "name": "gpt-4o canary",
      "description": "Send 10% of gpt-4o chat traffic to v3",
      "cel_expression": "model == \"gpt-4o\" && request_type == \"chat_completion\"",
      "traffic_distribution": [
        { "version": "2", "percentage": 90 },
        { "version": "3", "percentage": 10 }
      ],
      "created_at": "2026-09-22T10:04:11Z",
      "updated_at": "2026-09-22T10:04:11Z"
    }
    ```

    | Field | Type | Required | Description |
    | - | - | - | - |
    | `prompt_id` | string | Yes | ID of the prompt this deployment routes. Create only. |
    | `name` | string | Yes | Display name. Unique across **all** deployments, not just this prompt. |
    | `description` | string | No | Free text shown in the deployments list. |
    | `cel_expression` | string | No | Matching rule. Empty or `true` matches every request for the prompt. Validated and compiled on save. |
    | `query` | object | No | The rule-builder representation of the expression. The UI sends it so it can re-open the visual builder; it is not evaluated at request time. |
    | `traffic_distribution` | array | No | Entries of `{ "version": "<number as string>", "percentage": <int> }`. Percentages must sum to exactly `100`. A deployment without one never matches. |
