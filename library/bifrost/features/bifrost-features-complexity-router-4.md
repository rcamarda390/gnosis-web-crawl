---
title: "Complexity Router: Configuration (cont. 5)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/complexity-router.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Complexity Router: Configuration (cont. 5)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-complexity-router.md
  - by-subject/bifrost/features/bifrost-features-complexity-router-3.md
  - by-subject/bifrost/features/bifrost-features-complexity-router-5.md
---

# Complexity Router

> Source: https://docs.getbifrost.ai/features/complexity-router.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Complexity Router: Configuration (cont. 5).

## Configuration (cont. 5)

> * The reset endpoint restores only the reference phrases.

> [tab] config.json
>
> Use governance.complexity_analyzer_config. It is deprecated and will be replaced in v3.0.0; routers use the top-level [model_routers](by-subject/bifrost/features/bifrost-features-routers.md) list, which takes the same settings.
>
> ```json theme={null}
> {
>   "governance": {
>     "complexity_analyzer_config": {
>       "classifier": "decision",
>       "decision": {
>         "provider": "typesafe",
>         "model": "jev-latest",
>         "previous_message_count": 1,
>         "timeout": "1.5s"
>       },
>       "session": { "enabled": true },
>       "keywords": {
>         "simple_keywords": ["fix the grammar in this sentence."],
>         "medium_keywords": ["apply a standard method to this technical question."],
>         "complex_keywords": ["design a solution under several competing constraints."]
>       }
>     }
>   }
> }
> ```
>
> Semantic with an LLM fallback (for a decision-model fallback, set semantic.fallback to decision and drop the llm block):
>
> ```json theme={null}
> {
>   "governance": {
>     "complexity_analyzer_config": {
>       "semantic": {
>         "provider": "openai",
>         "embedding_model": "text-embedding-3-small",
>         "timeout": "1.5s",
>         "min_similarity": 0,
>         "message_history_count": 1,
>         "count_toward_budgets": false,
>         "vector_store": "embedded",
>         "fallback": "llm"
>       },
>       "llm": {
>         "provider": "openai",
>         "model": "gpt-4o-mini",
>         "timeout": "4s",
>         "prompt": "",
>         "message_history_count": 1,
>         "count_toward_budgets": false
>       },
>       "session": {
>         "enabled": true
>       },
>       "keywords": {
>         "simple_keywords": ["what is a mutex?", "fix the grammar in this sentence."],
>         "medium_keywords": ["add api-key auth: hash the keys, reject revoked ones, and never log them."],

## Configuration (cont. 6)

>         "complex_keywords": ["balance testing, prescribing rules, and staffing against rising resistant infections."]
>       }
>     }
>   }
> }
> ```
>
> Every field is described in the [classifier settings reference](by-subject/bifrost/features/bifrost-features-routers.md).

## Classifier status and warmup

GET /api/routing/complexity-analyzer-status and the badge in the page header report Semantic's warmup state (disabled, warming, ready, or failed), whether an llm block is configured, the shipped LLM fallback prompt (llm_default_prompt), and the shipped tier guidance (decision_defaults). POST /api/routing/complexity-analyzer-status/retry restarts a failed warmup. The decision model has no warmup and is not covered by the status.

The states work as they do for routers. See [Status and warmup](by-subject/bifrost/features/bifrost-features-routers.md).
