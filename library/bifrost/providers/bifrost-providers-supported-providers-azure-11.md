---
title: "Azure: 10. Decisions"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/azure.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Azure: 10. Decisions."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure-10.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure-12.md
---

# Azure

> Source: https://docs.getbifrost.ai/providers/supported-providers/azure.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Azure: 10. Decisions.

## 10. Decisions

Two kinds of Azure deployment answer [/v1/decisions](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md), each on its own endpoint and in its own format:

| Model | Azure endpoint | Format |
| - | - | - |
| [gpt-6-luna](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/decisions) | /openai/v1/decisions | OpenAI's decisions format |
| [Microsoft-Decision-1](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/use-foundry-models-microsoft-decision) | /providers/microsoft/v1/systemone | TypeSafe's System One format |

Bifrost picks the endpoint by model name: a deployment of the gpt-6-luna family goes to /openai/v1/decisions, and any other deployment to /providers/microsoft/v1/systemone. Azure sends the deployment name as the model, so when your deployment is named differently, map the model name to it with a key alias. Bifrost then recognizes the deployment by the alias name:

```json theme={null}
{ "aliases": { "gpt-6-luna": "my-luna-deployment", "Microsoft-Decision-1": "my-decision-deployment" } }
```

## gpt-6-luna

```bash theme={null}
curl http://localhost:8080/v1/decisions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "azure/gpt-6-luna",
    "input": "Customer message: I was double charged and nobody replied to my two emails.",
    "questions": [
      { "type": "predicate", "name": "is_frustrated", "instructions": "Is the customer frustrated?" },
      { "type": "choice", "name": "category", "instructions": "Pick the ticket category",
        "choices": [ { "value": "billing" }, { "value": "bug" }, { "value": "other" } ] }
    ]
  }'
```

Bifrost calls POST {endpoint}/openai/v1/decisions in OpenAI's decisions format, so requests and answers map as on [OpenAI](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md), including input_image parts (a base64 data URL or a public HTTPS URL). Authentication (API key, Entra ID, or managed identity) is applied as for every other Azure call, and no api-version is sent. Azure is rolling the endpoint out by region; a deployment in a region without it returns Azure's own error. See Microsoft's [Decisions API guide](https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/decisions) for availability and limits.

## Microsoft-Decision-1

```bash theme={null}
curl http://localhost:8080/v1/decisions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "azure/Microsoft-Decision-1",
    "input": "Customer message: I was double charged and nobody replied to my two emails.",
    "questions": [
      { "type": "predicate", "name": "is_frustrated", "instructions": "Is the customer frustrated?" }
    ]
  }'
```

Bifrost calls POST {endpoint}/providers/microsoft/v1/systemone, which uses TypeSafe's System One format, so questions are converted as on [TypeSafe](by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe.md). Authentication (API key, Entra ID, or managed identity) is applied as for every other Azure call, and no api-version is sent. Differences from TypeSafe:

* Text only. An input_image part is rejected by Bifrost with a 400; the model would otherwise read it as text.
* Strict top-level fields. An extra field forwarded with x-bf-passthrough-extra-params comes back as Azure's 400 (Unrecognized request argument supplied).
* Limits. Choice questions take 2-255 options and score questions 2-10 levels; the context window is 32,768 tokens.
* No response id. Azure's x-request-id is in extra_fields.provider_response_headers.

Bifrost does not otherwise gate decisions on Azure by model name: a deployment that serves neither endpoint returns Azure's own error. With [convert_decision_to_responses](by-subject/bifrost/features/bifrost-features-compat-plugin.md) on, gpt-6-luna and Microsoft-Decision-1 are still served natively. A [router](by-subject/bifrost/features/bifrost-features-routers.md) can use Microsoft-Decision-1 as its classifier.
