---
title: "Routers: Test a router"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers: Test a router."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers.md
  - by-subject/bifrost/features/bifrost-features-routers-15.md
  - by-subject/bifrost/features/bifrost-features-routers-17.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers: Test a router.

## Test a router

POST /api/routing/model-routers/{router_id}/classify classifies up to 100 statements with the router as it is served now, and returns the tier each one gets. Use it to check a router's phrases, guidance, min_similarity, or decision model against a labelled set before live traffic depends on it. It works on a router that is off.

```bash theme={null}
curl -X POST http://localhost:8080/api/routing/model-routers/support/classify \
  -H "Content-Type: application/json" \
  -d '{
    "inputs": [
      { "id": "row-1", "text": "how do I reset my password?", "expected_tier": "SIMPLE" },
      { "id": "row-2", "text": "now do the same for the EU region",
        "previous_user_messages": ["move our US SSO setup to the new identity provider"],
        "expected_tier": "COMPLEX" }
    ]
  }'
```

* Each statement is classified as the latest user turn of a chat request, through the same extraction, classifier, and fallbacks as live traffic. Nothing is saved, and no session tier is read or moved.
* Each result has the tier (omitted when there is none), the mechanism, the score or confidence, the matched_exemplar, the answering model, and the routing trace. When a semantic match falls below min_similarity, the nearest phrase is reported as semantic_miss, so you can tell whether to add phrases or lower the floor.
* The summary counts results per tier (with UNCLASSIFIED), and for labelled statements gives accuracy and a confusion matrix keyed by expected tier, then given tier.
* Limits: 1 to 100 statements per call and 32 KiB per statement, including previous messages. Unknown fields, such as a misspelled expected_teir, are a 400.

> [!NOTE]
>
> A decision-model or LLM router, or one that falls back to them, makes one billed model call per statement that reaches it.

## Phrase suggestions

A semantic router is only as good as its reference phrases. Phrase suggestions write those phrases for you from your own traffic. A run groups the router's recent requests by similarity, finds the groups the router handles badly today, and proposes phrases and a tier for each. Nothing reaches live routing until you add the phrases.

* Semantic only. Suggestions need semantic as the router's primary classifier. Switching a router to another classifier turns them off.
* A shared vector store. Sampled requests are kept in the top-level vector_store: Weaviate, Qdrant, Redis, Pinecone, or pgvector. With Chromem, or no vector store, nothing is sampled and runs are refused.
* Logged request content. Suggestion examples, the phrase-writing model, and the impact replay all read request text from the logs. Only the vector and routing details are kept in the vector store.
* A chat model to write the phrases, and optionally a model to decide each suggestion's tier.

> [!NOTE]
>
> The Suggestions tab is behind the phrase-suggestions feature flag, which is off by default. Turn it on in Settings > Feature Flags, with PUT /api/feature-flags/phrase-suggestions, or under feature_flags.flags in config.json. The flag only hides the dashboard: the suggestion APIs, sampling, and scheduled runs work as the router's settings say, flag on or off.
