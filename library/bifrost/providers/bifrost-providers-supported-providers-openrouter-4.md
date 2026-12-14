---
title: "OpenRouter: Decisions"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/openrouter.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use OpenRouter: Decisions."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openrouter.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-openrouter-3.md
---

# OpenRouter

> Source: https://docs.getbifrost.ai/providers/supported-providers/openrouter.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use OpenRouter: Decisions.

## Decisions

OpenRouter hosts System One decision models, such as TypeSafe's jev family and Cloudflare's Clef. Call them on [/v1/decisions](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md) with your OpenRouter key:

```bash theme={null}
curl http://localhost:8080/v1/decisions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "openrouter/~typesafe/jev-latest",
    "input": "Customer message: I was double charged and nobody replied to my two emails.",
    "questions": [
      { "type": "predicate", "name": "is_frustrated", "instructions": "Is the customer frustrated?" }
    ]
  }'
```

Bifrost calls OpenRouter's /api/alpha/decisions, which uses TypeSafe's System One format, so questions are converted as on [TypeSafe](by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe.md). Differences from TypeSafe:

* Images are supported. input_image parts are sent in order with the message text.
* safety_identifier is sent as OpenRouter's user.
* Cost comes from OpenRouter's billed amount (usage.cost), not a price estimate, and is used for logs and budgets.
* The response model is the resolved version, for example typesafe/jev-1.13-20260917.

OpenRouter decides which models it serves for decisions. A new decision model works as soon as OpenRouter lists it; any other model, such as a chat model, returns OpenRouter's own error. Decision models appear in Bifrost's model list even though OpenRouter's default model list omits them.

## Unsupported Features

| Feature | Reason |
| - | - |
| Image Generation | Not offered by OpenRouter API |
| Streaming Speech/TTS | Not offered by OpenRouter API |
| Streaming Transcription/STT | Not offered by OpenRouter API |
| Batch Operations | Not offered by OpenRouter API |
| File Management | Not offered by OpenRouter API |

## Caveats

> [accordion] Cache Control Stripped
>
> Severity: Medium
> Behavior: Anthropic cache control directives are removed
> Impact: Prompt caching features unavailable
> Code: Stripped during JSON marshaling

> [accordion] Parameter Filtering
>
> Severity: Low
> Behavior: OpenAI-specific parameters filtered
> Impact: prompt\_cache\_key, verbosity, store removed
> Code: filterOpenAISpecificParameters

> [accordion] User Field Size Limit
>
> Severity: Low
> Behavior: User field > 64 characters silently dropped
> Impact: Longer user identifiers are lost
> Code: SanitizeUserField enforces 64-char max
