---
title: "Telemetry: Upstream Provider Metrics (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/telemetry.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Telemetry: Upstream Provider Metrics (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-telemetry.md
  - by-subject/bifrost/features/bifrost-features-telemetry-3.md
---

# Telemetry

> Source: https://docs.getbifrost.ai/features/telemetry.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Telemetry: Upstream Provider Metrics (cont. 1).

## Upstream Provider Metrics (cont. 1)

| Metric | Type | Description | Labels |
| - | - | - | - |
| bifrost_provider_key_up | Gauge | Per-key health: 1 after a successful attempt, 0 after a failed attempt, except a failure that says nothing about the key's health (model_access, model_gone, region_blocked), which leaves it unchanged | provider, key_id, key_name |
| bifrost_key_rotation_events_total | Counter | Key rotations triggered by per-key failures (rate limit, rejected credential, exhausted quota, model this key cannot reach, retired model, region block), one increment per actual swap | provider, requested_model, key_id, key_name, fail_reason |
| bifrost_request_retries | Histogram | Number of retries used per request (observed once per request; buckets 0,1,2,3,5,10). | Base Labels |
| bifrost_routing_embedding_requests_total | Counter | Embedding calls made by semantic complexity routing | provider, model, phase (request or warmup) |
| bifrost_routing_embedding_cost_total | Counter | Cost in USD of semantic complexity routing embeddings | provider, model, phase (request or warmup) |
| bifrost_routing_llm_requests_total | Counter | Chat completions made by the semantic router's LLM fallback | provider, model |
| bifrost_routing_llm_cost_total | Counter | Cost in USD of those LLM fallback completions | provider, model |

Base Labels:

## Upstream Provider Metrics (cont. 2)

* provider: AI provider name (e.g., openai, anthropic, azure)
* model: Model name (e.g., gpt-4o-mini, claude-3-sonnet)
* alias: Alias resolved to this model (empty if none)
* method: Request type (chat, text, embedding, speech, transcription)
* app: Calling client classified from the User-Agent (Claude Code, Cursor, Codex CLI, ..., API, or Other); empty when no User-Agent was sent
* virtual_key_id: Virtual key ID
* virtual_key_name: Virtual key name
* routing_engine_used: Comma-separated routing engines used (routing-rule, governance, loadbalancing, model-catalog, core). core is emitted when the Bifrost orchestrator itself makes a routing decision — i.e. a fallback transition or a retry transition.
* routing_rule_id: Routing rule ID that matched the request
* routing_rule_name: Routing rule name that matched the request
* complexity_tier: Complexity tier used for routing (SIMPLE / MEDIUM / COMPLEX); empty when no routing rule referenced complexity_tier
* complexity_mechanism: How the effective complexity tier was determined (semantic, decision, llm, session, or skipped when no tier was produced). The semantic similarity score is not a label because it has unbounded cardinality; it is recorded in request logs and traces. Decision-model confidence is recorded in the routing decision log
* selected_key_id: ID of the key that successfully served the request (empty string "" on final errors)
* selected_key_name: Name of the key that successfully served the request (empty string "" on final errors)
* fallback_index: Fallback index (0 for first attempt, 1 for second attempt, etc.)
* team_id / team_name: Team identifiers (empty when governance is not used)
* customer_id / customer_name: Customer identifiers (empty when governance is not used)
* custom labels: Custom labels configured in the Bifrost configuration
