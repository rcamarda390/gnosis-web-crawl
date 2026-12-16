---
title: "Routing: POST /api/routing/model-routers/{router_id}/classify: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Routing: POST /api/routing/model-routers/{router_id}/classify: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-routing.md
  - by-subject/bifrost-api/general/bifrost-api-routing-55.md
  - by-subject/bifrost-api/general/bifrost-api-routing-57.md
---

# Routing

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#routing · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Routing: POST /api/routing/model-routers/{router_id}/classify: responses (cont. 1).

## POST /api/routing/model-routers/{router_id}/classify: responses (cont. 1)

- router_id: string
- router_name: string
- classifier: string. The router's primary classifier.. One of: semantic, decision, llm
- results: array of object
  - index: integer. The statement's position in the request.
  - id: string
  - text: string
  - expected_tier: string
  - correct: boolean. Whether the statement got its expected tier. Present only for a labelled statement.
  - tier: string. The tier the router gives the statement. Omitted when it gives none, which live traffic would route without a tier.. One of: SIMPLE, MEDIUM, COMPLEX
  - mechanism: string. The classifier that answered, or skipped when none produced a tier.. One of: semantic, decision, llm, skipped
  - score: number. Similarity to the matched exemplar, for a semantic answer, on the vector store's own scale - raw cosine for chromem, Qdrant, Pinecone and Redis, certainty for Weaviate - the scale min_similarity is compared against.
  - confidence: number. The decision model's confidence, when it reports or implies one.
  - matched_exemplar: string. The exemplar phrase a semantic answer matched.
  - model: string. The provider/model that answered, for a decision-model or LLM answer.
  - semantic_miss: object. The nearest exemplar when semantic similarity fell below min_similarity, kept even if a fallback classifier then answered. Raise the exemplars or lower min_similarity to turn a miss into a match.
    - tier: string
    - score: number. Similarity to the nearest exemplar, on the same scale as score, below min_similarity.
    - min_similarity: number
    - matched_exemplar: string
  - trace: array of object. The routing engine log lines this statement produced, as they appear on a request log.
    - engine: string
    - level: string
    - message: string
    - timestamp: integer. Unix milliseconds.
- summary: object
  - total: integer
  - tiers: object. How many statements got each tier. UNCLASSIFIED counts statements that got none.
    - SIMPLE: integer
    - MEDIUM: integer

## POST /api/routing/model-routers/{router_id}/classify: responses (cont. 2)

    - COMPLEX: integer
    - UNCLASSIFIED: integer
  - labeled: integer. Statements sent with an expected_tier.
  - correct: integer. Labelled statements that got their expected tier.
  - accuracy: number. correct / labeled. Omitted when nothing is labelled.
  - confusion: object, map of string to object, map of string to integer. Counts keyed by expected tier, then by the tier given (UNCLASSIFIED for none). Omitted when nothing is labelled.

Response 400: Bad request. Schema: BifrostError

Response 404: The model router is not saved. Schema: BifrostError

Response 503: Classification is not available on this deployment, the routing plugin is not loaded, the model router is saved but not loaded, or classifying failed for another reason; the message says which.. Schema: BifrostError

## POST /api/routing/model-routers/{router_id}/phrases

Add phrases to a model router

Appends phrases, by tier, to the router's saved phrase bank and serves it; the one phrase suggestion endpoint that changes routing. A phrase its tier already holds is skipped and reported. A phrase another tier holds, a bank past its phrase limit, or a suggestion named that is not the router's or not open refuses the request, and nothing is saved. Once the phrases are saved, the suggestions named are marked accepted: the phrases stay saved even when one cannot be (a run superseded it meanwhile, or its status could not be written), and accepted lists only those that were. The router is served again even when every phrase was already there, so a retry after a failed reload reaches it. Unknown fields are refused with 400. Changed phrases are re-embedded in the background, as any phrase save is.

Operation ID: addModelRouterPhrases. Auth: ManagementBearerAuth or BasicAuth.

## POST /api/routing/model-routers/{router_id}/phrases: parameters

| Name | In | Required | Type | Description |
|---|---|---|---|---|
| router_id | path | yes | string | The model router; an unknown router is 404. |
