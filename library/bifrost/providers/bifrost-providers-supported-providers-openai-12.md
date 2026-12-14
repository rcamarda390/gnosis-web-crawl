---
title: "OpenAI: 15. Decisions"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/openai.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OpenAI: 15. Decisions."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openai-11.md
---

# OpenAI

> Source: https://docs.getbifrost.ai/providers/supported-providers/openai.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OpenAI: 15. Decisions.

## 15. Decisions

Decision models such as gpt-6-luna are served on OpenAI's native POST /v1/decisions. Send them a request on Bifrost's [/v1/decisions](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md) like any other decision model:

```bash theme={null}
curl http://localhost:8080/v1/decisions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openai/gpt-6-luna",
    "input": "Customer message: I was double charged and nobody replied.",
    "questions": [
      { "type": "predicate", "name": "is_frustrated", "instructions": "Is the customer frustrated?" },
      { "type": "choice", "name": "category", "instructions": "Pick the ticket category",
        "choices": [ { "value": "billing" }, { "value": "bug" }, { "value": "other" } ] }
    ]
  }'
```

A model is sent to the decisions endpoint when the model datasheet marks it supports_decisions, so a newly released decisions model needs only a datasheet entry. Without the datasheet, the gpt-6-luna family is recognized by name. With convert_decision_to_responses off (the default), any other OpenAI model returns unsupported_operation on decision requests. With it on, Bifrost answers them through the model's Responses API instead; see [Decision-to-Responses Emulation](by-subject/bifrost/features/bifrost-features-compat-plugin.md).

OpenAI takes text where /v1/decisions also carries TypeSafe's structured values, so these are converted before the request is sent, the same way they are rendered for a chat model:

| Request detail | Sent to OpenAI as |
| - | - |
| Structured input (an object) | its JSON as text |
| Structured instructions or choice and level description | its JSON as text |
| A predicate's criteria | appended to the question's instructions |
| A level without a label | labelled by its index ("0", "1", ...) |

## 15. Decisions (cont. 1)

A request whose input is null is rejected with a 400 for the OpenAI attempt, since OpenAI requires one; a configured fallback can still serve it, and if every fallback fails too, the response carries the first attempt's error. A request with no input key at all is rejected before any provider is tried.

Input items are sent unchanged: messages with their input_text, input_image (with its detail), input_json, output_text, and refusal parts, an assistant message's phase, and function calls, custom tool calls, and their outputs. OpenAI's decision models read images, unlike TypeSafe-based models. A part of any other type is rejected with a 400, and a message's id and status are not sent.

Instructions written as a list of input_text, input_image, and input_json parts are sent as parts; a predicate's criteria are added as a final text part. prompt_cache_key, prompt_cache_options, and prompt_cache_breakpoint on input parts are forwarded.

OpenAI SDKs can call the same endpoint through Bifrost at /openai/v1/decisions, which takes OpenAI's request: a top-level state, and a field a question, choice, or level does not define (such as criteria), are rejected with a 400, while other top-level fields a newer SDK sends are forwarded unchanged. See [OpenAI SDK](by-subject/bifrost/integrations/bifrost-integrations-openai-sdk-overview.md).

Endpoint: POST /v1/decisions

## Common Error Codes

HTTP Status → Error Type mapping:

* 400 - invalid_request_error
* 401 - authentication_error
* 403 - permission_error
* 404 - not_found_error
* 429 - rate_limit_error
* 500 - api_error
