---
title: "Complexity Router: Configuration (cont. 4)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/complexity-router.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Complexity Router: Configuration (cont. 4)."
relates_to: ["bifrost-features-governance-complexity-router", "bifrost-features-governance-complexity-router-5", "bifrost-features-governance-complexity-router-7"]
---

# Complexity Router

> Source: https://docs.getbifrost.ai/features/governance/complexity-router.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Complexity Router: Configuration (cont. 4).

## Configuration (cont. 4)

    | Field | Type | Default | Description |
    | - | - | - | - |
    | `semantic.provider` | string | Required | Provider used for embedding calls; must have an enabled key |
    | `semantic.embedding_model` | string | Required | Embedding model (e.g. `text-embedding-3-small`) |
    | `semantic.timeout` | duration | `1.5s` | Ceiling on the inline embedding call; exceeding it skips tier routing for that request |
    | `semantic.min_similarity` | number | `0` | Similarity floor. Below it no tier is published. `0` accepts the nearest eligible match |
    | `semantic.message_history_count` | integer | `1` | Number of recent user messages joined into the embedded text (1–10) |
    | `semantic.count_toward_budgets` | boolean | `false` | Count embedding usage toward virtual-key budgets (record-only, never enforced) |
    | `semantic.vector_store` | string | `embedded` | Where phrase vectors are kept. `embedded` uses Bifrost's built-in in-memory store, which is private to one node and re-embeds every phrase on restart. `vector_store` uses the configured top-level `vector_store`; with a shared backend (Qdrant, Weaviate, Redis, Pinecone) vectors are shared between nodes and survive restarts, while a Chromem backend stays node-local and only persists when its `path` is set. If no vector store is configured it falls back to `embedded` and says so in the status response and the log. See [Where phrase vectors live](#where-phrase-vectors-live). |
    | `semantic.fallback` | string | `none` | What answers when semantic classification produces no tier: `none` records the request as skipped; `llm` asks the model configured in `llm` below. Requires `llm` to be set |
    | `llm.provider` | string | Required when `fallback` is `llm` | Provider used to run the classification chat completion; must have an enabled key |

## Configuration (cont. 5)

    | Field | Type | Default | Description |
    | - | - | - | - |
    | `llm.model` | string | Required when `fallback` is `llm` | Chat model asked to name the tier. Pick a small, fast one; every fallback classification waits on one completion |
    | `llm.timeout` | duration | `4s` | Ceiling on the classification completion; exceeding it skips tier routing for that request |
    | `llm.prompt` | string | Shipped default guidance | Replaces the shipped classification guidance (max 4,000 characters). The tier-name and response-format reinforcement is appended by Bifrost regardless and cannot be edited |
    | `llm.message_history_count` | integer | `1` | Number of recent user messages sent to the classifier, oldest first (1–10) |
    | `llm.count_toward_budgets` | boolean | `false` | Count classification completion cost toward virtual-key budgets (record-only, never enforced) |
    | `session.enabled` | boolean | `false` | Retain the highest observed tier across normally sequential turns for 24 hours of inactivity. Requires `semantic`; overlapping requests for the same session are best-effort |
    | `keywords.simple_keywords` | string\[] | 50 built-in phrases | Reference phrases for the Simple tier |
    | `keywords.medium_keywords` | string\[] | 50 built-in phrases | Reference phrases for the Medium tier |
    | `keywords.complex_keywords` | string\[] | 50 built-in phrases | Reference phrases for the Complex tier |

    <Warning>
      Chromem is a node-local embedded backend, including when its `path` option persists data to disk. In a multi-pod deployment, give every pod its own path or volume. Do not mount one writable Chromem directory into multiple pods; use Qdrant, Redis, Pinecone, or Weaviate when replicas need a shared vector store.
    </Warning>
