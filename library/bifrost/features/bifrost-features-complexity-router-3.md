---
title: "Complexity Router: Configuration (cont. 3)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/complexity-router.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Complexity Router: Configuration (cont. 3)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-complexity-router.md
  - by-subject/bifrost/features/bifrost-features-complexity-router-2.md
  - by-subject/bifrost/features/bifrost-features-complexity-router-4.md
---

# Complexity Router

> Source: https://docs.getbifrost.ai/features/complexity-router.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Complexity Router: Configuration (cont. 3).

## Configuration (cont. 3)

> [tab] API
>
> > [!NOTE]
> >
> > The /api/routing/* endpoints are available in Bifrost v2.0.0 and above. On earlier versions use the /api/governance/* paths. The /api/routing/complexity-analyzer-* endpoints are deprecated and will be replaced in v3.0.0; routers use [/api/routing/model-routers](by-subject/bifrost/features/bifrost-features-routers.md).
>
> ```bash theme={null}
> # Get current configuration
> curl http://localhost:8080/api/routing/complexity-analyzer-config
>
> # Use the decision model as the primary classifier, overriding the Complex tier's definition
> curl -X PUT http://localhost:8080/api/routing/complexity-analyzer-config \
>   -H "Content-Type: application/json" \
>   -d '{
>     "classifier": "decision",
>     "decision": {
>       "provider": "typesafe",
>       "model": "jev-latest",
>       "previous_message_count": 1,
>       "timeout": "1.5s",
>       "criteria": {
>         "COMPLEX": {
>           "definition": "Advanced expertise combined with substantial reasoning, design, or changes that must stay consistent across several components."
>         }
>       }
>     },
>     "session": { "enabled": true },
>     "keywords": {
>       "simple_keywords": ["fix the grammar in this sentence."],
>       "medium_keywords": ["apply a standard method to this technical question."],
>       "complex_keywords": ["design a solution under several competing constraints."]
>     }
>   }'
>
> # Update embedding configuration and reference phrases
> curl -X PUT http://localhost:8080/api/routing/complexity-analyzer-config \
>   -H "Content-Type: application/json" \
>   -d '{
>     "semantic": {
>       "provider": "openai",
>       "embedding_model": "text-embedding-3-small",
>       "timeout": "1.5s",
>       "min_similarity": 0,
>       "message_history_count": 1,
>       "count_toward_budgets": false,
>       "vector_store": "embedded",
>       "fallback": "none"
>     },
>     "session": {
>       "enabled": true
>     },
>     "keywords": {

## Configuration (cont. 4)

>       "simple_keywords": ["what is a mutex?", "fix the grammar in this sentence."],
>       "medium_keywords": ["add api-key auth: hash the keys, reject revoked ones, and never log them."],
>       "complex_keywords": ["balance testing, prescribing rules, and staffing against rising resistant infections."]
>     }
>   }'
>
> # Enable the LLM fallback classifier: set semantic.fallback to "llm" and add an llm block
> curl -X PUT http://localhost:8080/api/routing/complexity-analyzer-config \
>   -H "Content-Type: application/json" \
>   -d '{
>     "semantic": {
>       "provider": "openai",
>       "embedding_model": "text-embedding-3-small",
>       "fallback": "llm"
>     },
>     "llm": {
>       "provider": "openai",
>       "model": "gpt-4o-mini",
>       "timeout": "4s",
>       "message_history_count": 1,
>       "count_toward_budgets": false
>     },
>     "keywords": {
>       "simple_keywords": ["what is a mutex?", "fix the grammar in this sentence."],
>       "medium_keywords": ["add api-key auth: hash the keys, reject revoked ones, and never log them."],
>       "complex_keywords": ["balance testing, prescribing rules, and staffing against rising resistant infections."]
>     }
>   }'
>
> # Check semantic warmup status, LLM readiness, the default LLM prompt, and the default decision-model tier guidance
> curl http://localhost:8080/api/routing/complexity-analyzer-status
>
> # Restore built-in reference phrases (embedding configuration and decision-model tier guidance are preserved)
> curl -X POST http://localhost:8080/api/routing/complexity-analyzer-config/reset
> ```
>
> The update endpoint replaces the whole configuration:
>
> * All three keywords lists (the reference phrases) are required, even when the decision model is primary. Keep your saved phrases if you may switch back to Semantic.
> * Leaving out decision.criteria resets every tier to the shipped guidance. To change one field, GET the configuration, edit it, and PUT it back.
