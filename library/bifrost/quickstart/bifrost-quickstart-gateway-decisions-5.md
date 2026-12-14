---
title: "Decisions: Files (cont. 1)"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/decisions.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Decisions: Files (cont. 1)."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions-4.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions-6.md
---

# Decisions

> Source: https://docs.getbifrost.ai/quickstart/gateway/decisions.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Decisions: Files (cont. 1).

## Files (cont. 1)

Structured data: an object, sent to System One models (TypeSafe, Clef, Perplexity, Baseten, Ollama, Azure, Databricks, vLLM, SGLang, Laya, Nimble) as is, and to OpenAI and Gemini as JSON text.

```json theme={null}
"input": { "ticket_id": 4812, "message": "I was double charged.", "plan": "pro" }
```

null: no input. OpenAI rejects it with a 400, Clef rejects it with a 422, and Bifrost rejects it with a 400 for vLLM and SGLang, which would otherwise answer without evidence.

## Questions

| Field | Meaning |
| - | - |
| type | predicate: probability that a statement is true. choice: which option fits. score: a level on an ordered scale (may fall between levels). box: where the instructions' subject is in an image (TypeSafe Jev 1.14: jev-preview, jev-1.14.0) |
| name | Optional. Echoed on the answer so you can match it up |
| instructions | A string, or structured data (object or array): sent as is to System One models, as JSON text to OpenAI |
| criteria | Predicate only, optional: what true and false mean. Appended to the instructions for models without a criteria field |
| choices | Choice only: each option's value (string or boolean) and optional description |
| levels | Score only: the levels in order, each with a label and optional description |

safety_identifier (optional) is a stable end-user ID. It is sent to OpenAI, and to OpenRouter as user; other providers do not take one.

Provider-only fields, such as Laya's min_confidence, go at the top level of the body with the header x-bf-passthrough-extra-params: true.

## Response

```json theme={null}
{
  "model": "jev-1.13.0",
  "answers": [
    { "type": "predicate", "name": "is_frustrated", "probability": 0.98 },
    {
      "type": "choice",
      "name": "category",
      "choice": "billing",
      "confidence": 1,
      "probabilities": [
        { "value": "billing", "probability": 1 },
        { "value": "bug", "probability": 0 },
        { "value": "other", "probability": 0 }
      ]
    },
    {
      "type": "score",
      "name": "urgency",
      "score": 2,
      "confidence": 1,
      "probabilities": [
        { "value": 0, "label": "low", "probability": 0 },
        { "value": 1, "label": "medium", "probability": 0 },
        { "value": 2, "label": "high", "probability": 1 }
      ],
      "legend": { "0": "low: can wait a week", "1": "medium: should be answered soon", "2": "high: needs a reply today" }
    }
  ],
  "usage": { "prompt_tokens": 437, "completion_tokens": 72, "total_tokens": 509 }
}
```

There is one answer per question, in question order, with the question's type. A box answer carries box: its top, bottom, left, and right edges, each a fraction from 0 to 1 of the image measured from its top-left. confidence, probabilities, and legend appear when the model supplies them. A model that declines a question answers it with "type": "refusal".

### Provider-Specific Fields

Some providers return extra fields. They appear only when that provider supplies them.

| Provider | Where | Fields |
| - | - | - |
| Laya | Answer | answer_confidence (calibrated probability of the reported answer), action, and, when min_confidence is set, abstention (passed, abstained, or unevaluated), abstention_threshold, low_confidence |
| Laya | Response | routing: the checkpoint that answered and why |
| Laya | usage | state_tokens, state_tokens_dropped, truncated, truncated_questions |

## Fallbacks

Add fallbacks to try other models in order when one fails, including when it rejects an input it cannot read (an image sent to TypeSafe, for example). Fallbacks can cross providers:

```json theme={null}
{
  "model": "typesafe/jev-latest",
  "fallbacks": ["cloudflare/clef-flash", "openai/gpt-6-luna"],
  "input": "Customer message: I was double charged and nobody replied to my two emails.",
  "questions": [
    { "type": "predicate", "name": "is_frustrated", "instructions": "Is the customer frustrated?" }
  ]
}
```
