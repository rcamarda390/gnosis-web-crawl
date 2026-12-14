---
title: "Routers: Configure suggestions"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers: Configure suggestions."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers.md
  - by-subject/bifrost/features/bifrost-features-routers-17.md
  - by-subject/bifrost/features/bifrost-features-routers-19.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers: Configure suggestions.

## Configure suggestions

> [tab] Web UI
>
> On a semantic router's page, open the Suggestions tab and select Turn on suggestions, or the settings icon on the run card.
>
> Suggestion settings sheet with the Phrase suggestions switch on, a 100% sample rate, 7 days of lookback, a daily schedule with its first run, OpenAI gpt-4.1 as the phrase-writing model, and the phrase generation prompt
>
> * Phrase suggestions: sample requests and run on the schedule. While it is off, settings are kept and you can still start a run by hand.
> * Sampling: Sample rate (%) and Lookback (days).
> * Schedule: Run every (hours, days, or weeks) and First run, in your local time. Runs repeat every interval from the first run.
> * Phrase writing: the provider and model that write phrases, and the Phrase generation prompt.
> * Tier decision: decide tiers with an LLM or a Decision model, its model, and the prompt or tier choices it is sent.

> [tab] API
>
> Suggestions are part of the router's classifier settings, so send the suggestions block with the rest of them to PUT /api/routing/model-routers/{router_id}. A body with any classifier setting replaces the whole configuration, so start from GET /api/routing/model-routers/{router_id}:
>
> ```bash theme={null}
> curl -s http://localhost:8080/api/routing/model-routers/support \
>   | jq '{classifier, semantic, decision, llm, session, keywords, tier_boundaries}
>       | with_entries(select(.value != null))
>       | .suggestions = {
>           enabled: true, sample_rate: 0.1, lookback_days: 7,
>           schedule: {every: "1d", start_at: "2026-11-20T03:00:00Z"},
>           provider: "openai", model: "gpt-4.1"}' \
>   | curl -X PUT http://localhost:8080/api/routing/model-routers/support \
>       -H "Content-Type: application/json" -d @-
> ```

## Configure suggestions (cont. 1)

> [tab] config.json
>
> Add a suggestions block to a semantic entry in model_routers:
>
> ```json theme={null}
> {
>   "model_routers": [
>     {
>       "id": "support",
>       "name": "Support",
>       "classifier": "semantic",
>       "semantic": {
>         "provider": "openai",
>         "embedding_model": "text-embedding-3-small",
>         "min_similarity": 0.4
>       },
>       "keywords": {
>         "simple_keywords": ["how do I reset my password?"],
>         "medium_keywords": ["why is my invoice higher than last month?"],
>         "complex_keywords": ["plan a zero-downtime migration of our SSO setup."]
>       },
>       "suggestions": {
>         "enabled": true,
>         "sample_rate": 0.1,
>         "lookback_days": 7,
>         "schedule": { "every": "1d", "start_at": "2026-11-20T03:00:00Z" },
>         "provider": "openai",
>         "model": "gpt-4.1",
>         "tier": { "classifier": "llm" }
>       }
>     }
>   ],
>   "vector_store": {
>     "enabled": true,
>     "type": "weaviate",
>     "config": { "scheme": "http", "host": "localhost:9000" }
>   }
> }
> ```
>
> In Helm, bifrost.modelRouters[].suggestions takes the same block.
