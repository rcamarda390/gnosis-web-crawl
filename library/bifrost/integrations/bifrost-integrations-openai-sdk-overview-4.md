---
title: "Overview: Decisions API"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/openai-sdk/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Overview: Decisions API."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-openai-sdk-overview.md
  - by-subject/bifrost/integrations/bifrost-integrations-openai-sdk-overview-3.md
---

# Overview

> Source: https://docs.getbifrost.ai/integrations/openai-sdk/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Overview: Decisions API.

## Decisions API

OpenAI's Decisions API works through Bifrost with the same base_url, at /openai/v1/decisions (or /openai/decisions). Any decision model can answer, on any provider that serves one: OpenAI's gpt-6-luna, TypeSafe's jev models, Clef on Cloudflare, Perplexity's deciders, and the others listed under [Decisions](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md). A chat model returns unsupported_operation unless convert_decision_to_responses is on, which emulates the answer through its Responses API ([details](by-subject/bifrost/features/bifrost-features-compat-plugin.md)). Answers come back in OpenAI's response shape, with name: null for a question sent without a name, plus Bifrost's extra_fields as on the other OpenAI routes; when raw responses are enabled and OpenAI served the request, OpenAI's own response body is returned instead. The request is OpenAI's: a top-level state and a field a question, choice, or level does not define, such as TypeSafe's criteria, are rejected with a 400 rather than translated, while other top-level fields a newer SDK sends are forwarded unchanged. For TypeSafe-only features, use [/v1/decisions](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md).

client.decisions.create requires an SDK with the Decisions resource: openai>=3.26.0 in Python or openai>=7.30.0 in Node.

```python theme={null}
response = client.decisions.create(
    model="gpt-6-luna",  # or "typesafe/jev-1.13.0"
    input="I was charged twice for my order and nobody has replied.",
    questions=[
        {"type": "predicate", "name": "is_frustrated", "instructions": "Is the customer frustrated?"},
        {
            "type": "choice",
            "name": "category",
            "instructions": "Pick the ticket category",
            "choices": [{"value": "billing"}, {"value": "bug"}, {"value": "other"}],
        },
    ],
)
for answer in response.answers:
    print(answer.type, answer.name)
```

## Decisions API (cont. 1)

An SDK version without the decisions resource can send the same body with its generic request method, for example client.post("/decisions", body={...}, cast_to=httpx.Response) in Python or client.post("/decisions", { body: {...} }) in Node. See [Decisions](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md) for the request fields.

## Supported Features

The OpenAI integration supports all features that are available in both the OpenAI SDK and Bifrost core functionality. If the OpenAI SDK supports a feature and Bifrost supports it, the integration will work seamlessly.

## Next Steps

* [Files and Batch API](by-subject/bifrost/integrations/bifrost-integrations-openai-sdk-files-and-batch.md) - File uploads and batch processing
* [Anthropic SDK](by-subject/bifrost/integrations/bifrost-integrations-anthropic-sdk-overview.md) - Claude integration patterns
* [Google GenAI SDK](https://docs.getbifrost.ai/integrations/genai-sdk) - Gemini integration patterns
* [Configuration](https://docs.getbifrost.ai/quickstart/README) - Bifrost setup and configuration
* [Core Features](https://docs.getbifrost.ai/features/) - Advanced Bifrost capabilities
