---
title: "Decisions: Providers (cont. 1)"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/decisions.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Decisions: Providers (cont. 1)."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions-3.md
---

# Decisions

> Source: https://docs.getbifrost.ai/quickstart/gateway/decisions.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Decisions: Providers (cont. 1).

## Providers (cont. 1)

| Provider | Example models | Bifrost endpoint | Images |
| - | - | - | - |
| [Azure](by-subject/bifrost/providers/bifrost-providers-supported-providers-azure.md) | azure/Microsoft-Decision-1 (a key alias maps it to your deployment) | /v1/decisions | No |
| [Databricks](by-subject/bifrost/providers/bifrost-providers-supported-providers-databricks.md) | databricks/ai_decide, databricks/system.ai.openjev-qwen35-4b, databricks/system.ai.typesafeai-jev-1-14-0 | /v1/decisions | System One models, by reference (see Images by Reference) |
| [vLLM](by-subject/bifrost/providers/bifrost-providers-supported-providers-vllm.md) | vllm/clef-flash, vllm/d1-3b, any loaded model | /v1/decisions | Depends on the model |
| [SGLang](by-subject/bifrost/providers/bifrost-providers-supported-providers-sgl.md) | sgl/clef-flash, sgl/kev-4b, any loaded model | /v1/decisions | Yes (Clef) |
| [Laya, Nimble](by-subject/bifrost/providers/bifrost-providers-self-hosted-decision-models.md) | laya/english, nimble/nimble-latest | /v1/decisions | No |

Every provider also answers on /openai/v1/decisions and /typesafe/v1/systemone when you send a provider/model name, so an OpenAI or TypeSafe SDK can reach any of them. File parts are accepted on /v1/decisions only, since neither of those APIs defines them. Each provider page covers its setup.

Chat models (for example openai/gpt-4o) have no decisions endpoint. By default they return 400 with code unsupported_operation; with the compat setting convert_decision_to_responses on, Bifrost emulates the answer through the model's Responses API. See [Decision-to-Responses Emulation](by-subject/bifrost/features/bifrost-features-compat-plugin.md).

## Basic Request

```bash theme={null}
curl --location 'http://localhost:8080/v1/decisions' \
--header 'Content-Type: application/json' \
--data '{
  "model": "typesafe/jev-1.13.0",
  "input": "Customer message: I was double charged and nobody replied to my two emails. I want a refund today.",
  "questions": [
    { "type": "predicate", "name": "is_frustrated", "instructions": "Is the customer frustrated?" },
    {
      "type": "choice",
      "name": "category",
      "instructions": "Pick the ticket category",
      "choices": [
        { "value": "billing", "description": "charges and refunds" },
        { "value": "bug", "description": "product defects" },
        { "value": "other", "description": "anything else" }
      ]
    },
    {
      "type": "score",
      "name": "urgency",
      "instructions": "Rate how urgently this needs a human reply",
      "levels": [
        { "label": "low", "description": "can wait a week" },
        { "label": "medium", "description": "should be answered soon" },
        { "label": "high", "description": "needs a reply today" }
      ]
    }
  ]
}'
```
