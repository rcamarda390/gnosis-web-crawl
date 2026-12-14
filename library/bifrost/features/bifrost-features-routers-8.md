---
title: "Routers: Classifier settings reference (cont. 2)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers: Classifier settings reference (cont. 2)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers.md
  - by-subject/bifrost/features/bifrost-features-routers-7.md
  - by-subject/bifrost/features/bifrost-features-routers-9.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers: Classifier settings reference (cont. 2).

## Classifier settings reference (cont. 2)

| Field | Type | Default | Description |
| - | - | - | - |
| semantic.min_similarity | number | 0 | Similarity floor. Below it no tier is published. 0 accepts the nearest eligible match |
| semantic.message_history_count | integer | 1 | Number of recent user messages joined into the embedded text (1 to 10) |
| semantic.count_toward_budgets | boolean | false | Count embedding usage toward virtual-key budgets (record-only, never enforced) |
| semantic.vector_store | string | embedded | Where phrase vectors are kept: embedded (in memory on each node, re-embedded on restart) or vector_store (the top-level vector_store). Use vector_store to share vectors across nodes; falls back to embedded, with a warning, when no vector store is configured |
| semantic.fallback | string | none | What answers when semantic classification produces no tier: none, llm, or decision. The llm choice requires an llm block; decision uses the decision block's model (Typesafe Jev by default) and settings |
| llm.provider | string | Required for an llm classifier or fallback | Provider used to run the classification chat completion; must have an enabled key |
| llm.model | string | Required for an llm classifier or fallback | Chat model asked to name the tier. Pick a small, fast one |
| llm.timeout | duration | 4s | Ceiling on the classification completion; exceeding it leaves the request without a tier |
| llm.prompt | string | Shipped default guidance | Replaces the shipped classification guidance (max 4,000 characters). The tier-name and response-format reinforcement is appended by Bifrost regardless and cannot be edited |
| llm.message_history_count | integer | 1 | Number of recent user messages sent to the classifier, oldest first (1 to 10) |
| llm.count_toward_budgets | boolean | false | Count classification completion cost toward virtual-key budgets (record-only, never enforced) |

## Classifier settings reference (cont. 3)

| Field | Type | Default | Description |
| - | - | - | - |
| suggestions | object | None | Phrase suggestions for a semantic router: sampling, schedule, and the models that write phrases and pick tiers |
| session.enabled | boolean | false | Retain the highest observed tier across normally sequential turns for 24 hours of inactivity. A semantic primary needs a semantic block; overlapping requests for the same session are best-effort |
| keywords.simple_keywords | string\[] | 50 built-in phrases | Reference phrases for the Simple tier; required, but unused by the decision model and the LLM classifier |
| keywords.medium_keywords | string\[] | 50 built-in phrases | Reference phrases for the Medium tier; required, but unused by the decision model and the LLM classifier |
| keywords.complex_keywords | string\[] | 50 built-in phrases | Reference phrases for the Complex tier; required, but unused by the decision model and the LLM classifier |

In split configuration mode, the decision block is applied as a whole: a change in config.json replaces the stored decision settings on the next start, including tier guidance edited in the dashboard.
