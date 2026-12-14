---
title: "Databricks: ai\\_decide"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/databricks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Databricks: ai\\_decide."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-databricks.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-databricks-5.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-databricks-7.md
---

# Databricks

> Source: https://docs.getbifrost.ai/providers/supported-providers/databricks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Databricks: ai\_decide.

## ai\_decide

Databricks' [ai_decide](https://docs.databricks.com/api/ai-functions/v1/ai-decide) AI Function (Beta) is a workspace function rather than a serving endpoint, so address it as databricks/ai_decide:

```bash theme={null}
curl http://localhost:8080/v1/decisions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "databricks/ai_decide",
    "input": "The API returns 500 on every call.",
    "questions": [
      { "type": "choice", "name": "team", "instructions": "Which team should handle this ticket?",
        "choices": [{ "value": "billing" }, { "value": "engineering" }, { "value": "support" }] }
    ]
  }'
```

Bifrost calls POST {workspace_url}/api/2.0/ai-functions/ai-decide with the key's personal access token or service principal. The workspace needs the AI Functions preview enabled, and the token needs the ai-functions scope (or all-apis for OAuth). The body is TypeSafe's System One format, so questions are converted as on [TypeSafe](by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe.md). Differences from TypeSafe:

* No model on the wire. ai_decide rejects a model field, so none is sent; the response reports ai_decide. Bifrost pins the function version with options.version: "1.0".
* Text only. An input_image part is rejected by Bifrost with a 400; the function would otherwise read it as text. An empty input is also a 400, since ai_decide answers a null state with no answers.
* Strict fields. An extra top-level or question field forwarded with x-bf-passthrough-extra-params comes back as Databricks' 400 (Unexpected parameters).
* Limits. Choice questions take 1-255 options and score questions 2-10 levels; every question needs instructions.
* No usage or response id. Databricks' x-request-id is in extra_fields.provider_response_headers, and a decision is priced at \$0 unless you add a [pricing override](by-subject/bifrost/providers/bifrost-providers-custom-pricing.md) for the Decisions request type.

## System One models

A workspace with Unity Catalog and Unity Gateway serves [System One models](https://docs.databricks.com/gcp/en/machine-learning/model-serving/query-systemone-models), such as OpenJev and TypeSafe AI Jev, by their Unity Catalog name:

```bash theme={null}
curl http://localhost:8080/v1/decisions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "databricks/system.ai.openjev-qwen35-4b",
    "input": "I was charged twice and need a refund today.",
    "questions": [
      { "type": "choice", "name": "intent", "instructions": "Classify the primary intent.",
        "choices": [{ "value": "billing" }, { "value": "refund" }, { "value": "other" }] }
    ]
  }'
```

Bifrost calls POST {workspace_url}/ai-gateway/typesafe/v1/systemone with the key's personal access token or service principal, which needs permission to execute the model service. The body and response are TypeSafe's System One format, so questions are converted as on [TypeSafe](by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe.md) and the Unity Catalog name is sent as the model. Bifrost recognizes OpenJev and TypeSafe AI Jev models by their Unity Catalog names (system.ai.openjev-* and system.ai.typesafeai-jev-*, such as system.ai.typesafeai-jev-1-14-0); their serving endpoint names, such as databricks-openjev-qwen35-4b, are not accepted on this route. Another System One model service needs a model catalog entry with supports_decisions. TypeSafe AI Jev is hosted by TypeSafe and needs the account's TypeSafe AI Models preview. Differences from TypeSafe:
