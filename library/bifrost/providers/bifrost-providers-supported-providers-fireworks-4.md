---
title: "Fireworks: Example"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/fireworks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Fireworks: Example."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-fireworks.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-fireworks-3.md
---

# Fireworks

> Source: https://docs.getbifrost.ai/providers/supported-providers/fireworks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Fireworks: Example.

## Example

```bash theme={null}
curl -X POST http://localhost:8080/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{
    "model": "fireworks/nomic-ai/nomic-embed-text-v1.5",
    "input": "embedding test"
  }'
```

Fireworks documents additional embedding-specific fields such as prompt_template, return_logits, and normalize. This page describes the standard embeddings flow currently covered by Bifrost.

## 5. Decisions (Rune)

Rune is Fireworks' decision model, served by POST /v1/systemone. It returns calibrated probabilities for typed questions instead of text, so it is reached through Bifrost's decision routes, not chat:

| Bifrost route | Request shape |
| - | - |
| /v1/decisions | Bifrost's normalized shape |
| /openai/v1/decisions | OpenAI's Decisions API |
| /typesafe/v1/systemone | TypeSafe's System One API |

Use fireworks/accounts/fireworks/models/rune as the model.

| Bifrost question type | Fireworks question type | Answer |
| - | - | - |
| predicate | noul | probability in \[0,1] |
| choice | choice | the option with the highest probability, with probabilities and confidence |
| score | score | probability-weighted level index, with probabilities, confidence, and legend |

The input becomes the System One state: text as a string, a structured input as an object, and a conversation as its list of messages, so assistant turns, tool calls, and tool outputs are read as evidence. A predicate's criteria are sent as they are.

```bash theme={null}
curl -X POST http://localhost:8080/v1/decisions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "fireworks/accounts/fireworks/models/rune",
    "input": "Customer: I was double charged and nobody replied.",
    "questions": [
      {"type": "predicate", "name": "is_frustrated", "instructions": "Is the customer frustrated?"}
    ]
  }'
```

Rune reads text only. Fireworks does not reject an image inside the state or an image sent by reference: it answers without reading it. Bifrost therefore refuses both with a 400 instead of returning an answer that never saw the image. Everything else Fireworks does not serve comes back as Fireworks' own error, such as a box question (422), a choice with more than 208 options (400), or a model that does not serve decisions (400).

## 5. Decisions (Rune) (cont. 1)

Cached input. Fireworks reports the input tokens it served from its prompt cache. Bifrost carries them as cached-read tokens on usage, and prices them at the model's cached-input rate.

> [!NOTE]
>
> Rune is not a chat model: a chat or Responses request for it fails upstream with This model only serves /v1/systemone. With the compat plugin's convert_decision_to_responses on, Bifrost still sends Rune to /v1/systemone, and emulates decisions only for Fireworks' chat models.

## 6. Unsupported Features

The following operations are still unsupported by the Fireworks provider in Bifrost:

| Feature | Status |
| - | - |
| Image generation / editing / variations | ❌ |
| Speech / TTS | ❌ |
| Transcription / STT | ❌ |
| Files | ❌ |
| Batch | ❌ |
| Count tokens | ❌ |
| Rerank | ❌ |

## 7. Caveats

> [accordion] Prompt Caching Semantics
>
> For Fireworks chat completions, Bifrost maps prompt_cache_key to Fireworks prompt_cache_isolation_key, which is the Fireworks body field for cache isolation. Fireworks also accepts the header form x-prompt-cache-isolation-key. For text completions, Bifrost extracts prompt_cache_key from extra_params and maps it to the same Fireworks body field. If you need Fireworks session-affinity behavior, pass user, configure x-session-affinity in provider extra headers, or send it through the HTTP gateway via x-bf-eh-x-session-affinity. Live cache-hit behavior remains model and deployment dependent.

> [accordion] Reasoning History
>
> Bifrost preserves assistant reasoning_content for Fireworks chat models that support reasoning history. Fireworks-specific reasoning controls such as reasoning_history are not given special typed handling in this provider page.
