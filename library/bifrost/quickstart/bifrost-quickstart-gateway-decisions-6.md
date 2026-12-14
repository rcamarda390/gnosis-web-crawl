---
title: "Decisions: Validation"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/decisions.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Decisions: Validation."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions-5.md
---

# Decisions

> Source: https://docs.getbifrost.ai/quickstart/gateway/decisions.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Decisions: Validation.

## Validation

Bifrost rejects these with a 400 before calling any provider:

* An unknown question type
* A choice question with no choices
* Two questions with the same name

The number of score levels is checked by each provider (TypeSafe, Azure and Databricks accept 2-10, Perplexity and Baseten 1-10, Gemini 2-255).

An input part one model cannot read fails only that attempt, so a fallback can still serve it. If every attempt fails, you get the first attempt's error.

## Map Form (Deprecated)

> [!WARNING]
>
> The map form is deprecated. It still works, but move to the request shape above.

Requests in the earlier map form are still served, and answered in the same form:

```json theme={null}
{
  "model": "typesafe/jev-1.13.0",
  "state": "Customer message: I was double charged and nobody replied to my two emails. I want a refund today.",
  "questions": {
    "is_frustrated": { "kind": "noul", "instructions": "Is the customer frustrated?" },
    "category": {
      "kind": "choice",
      "instructions": "Pick the ticket category",
      "criteria": { "billing": "charges and refunds", "bug": "product defects", "other": "anything else" }
    },
    "urgency": {
      "kind": "score",
      "instructions": "Rate how urgently this needs a human reply",
      "criteria": ["can wait a week", "should be answered soon", "needs a reply today"]
    }
  }
}
```

The response keys answers by question name, each with a kind and a value:

```json theme={null}
{
  "model": "jev-1.13.0",
  "answers": {
    "is_frustrated": { "kind": "noul", "value": 0.98 },
    "category": { "kind": "choice", "value": "billing", "confidence": 1, "probabilities": { "billing": 1, "bug": 0, "other": 0 } },
    "urgency": { "kind": "score", "value": 2, "confidence": 1, "probabilities": { "0": 0, "1": 0, "2": 1 } }
  }
}
```

Bifrost treats a body as the map form when questions is an object keyed by name instead of a list. A state sent alongside input is ignored.
