---
title: "Custom Pricing: Request type filtering"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/custom-pricing.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Custom Pricing: Request type filtering."
relates_to: ["bifrost-providers-custom-pricing", "bifrost-providers-custom-pricing-2", "bifrost-providers-custom-pricing-4"]
---

# Custom Pricing

> Source: https://docs.getbifrost.ai/providers/custom-pricing.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Custom Pricing: Request type filtering.

## Request type filtering

`request_types` is **required** and must contain at least one value. Only request types that have pricing support are accepted. Stream variants are treated identically to their base type - specifying `chat_completion` covers both streaming and non-streaming chat requests.

| Type | Description |
| - | - |
| `chat_completion` | Chat requests (streaming included) |
| `text_completion` | Legacy text completions (streaming included) |
| `responses` | Responses API requests (streaming included) |
| `embedding` | Embedding generation |
| `rerank` | Reranking |
| `speech` | Text-to-speech (streaming included) |
| `transcription` | Speech-to-text (streaming included) |
| `image_generation` | Image generation (streaming included) |
| `image_variation` | Image variation |
| `image_edit` | Image editing (streaming included) |
| `video_generation` | Video generation |
| `video_remix` | Video remixing |

***

## Creating an override

<Tabs group="config-method">
  <Tab title="Web UI">
    1. Navigate to **Models** → **Pricing Overrides** in the sidebar

           <img src="https://mintcdn.com/bifrost/aRrq3Eaiqd-A73Wp/media/ui-custom-pricing-table.png?fit=max&auto=format&n=aRrq3Eaiqd-A73Wp&q=85&s=b54178f2856bb7fe42f91421d5fa6922" alt="Pricing Overrides Table" width="3492" height="2366" data-path="media/ui-custom-pricing-table.png" />

    2. Click **Create Override**

    3. Fill in the form:
       * **Name** - a human-readable label
       * **Scope** - select the scope kind and provide the matching IDs
       * **Pattern** - enter the model name or wildcard prefix
       * **Match type** - choose **Exact** or **Wildcard**
       * **Request types** - select one or more request types (required)
       * **Pricing fields** - enter the price values you want to override (only non-zero fields are applied)

    4. Click **Save**

           <img src="https://mintcdn.com/bifrost/aRrq3Eaiqd-A73Wp/media/ui-custom-pricing-form.png?fit=max&auto=format&n=aRrq3Eaiqd-A73Wp&q=85&s=f1cdcb5777d1aad950ed6248cd972a7e" alt="Pricing Override Form" width="3492" height="2366" data-path="media/ui-custom-pricing-form.png" />
  </Tab>

  <Tab title="API">
    ```bash theme={null}
    curl -X POST http://localhost:8080/api/governance/pricing-overrides \
      -H "Content-Type: application/json" \
      -d '{
        "name": "GPT-4o reduced input cost",
        "scope_kind": "global",
        "match_type": "exact",
        "pattern": "gpt-4o",
        "request_types": ["chat_completion"],
        "patch": {
          "input_cost_per_token": 0.0000025,
          "output_cost_per_token": 0.000010
        }
      }'
    ```

    **Response:**
