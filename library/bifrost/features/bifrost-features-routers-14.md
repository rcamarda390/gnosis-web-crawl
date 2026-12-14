---
title: "Routers: Semantic classifier (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers: Semantic classifier (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers.md
  - by-subject/bifrost/features/bifrost-features-routers-13.md
  - by-subject/bifrost/features/bifrost-features-routers-15.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers: Semantic classifier (cont. 1).

## Semantic classifier (cont. 1)

In split configuration mode, config.json phrases are added to those already stored before the limit is checked. If the total is over 750, Bifrost logs a warning and keeps the stored configuration; shorten a list and restart.

Restore defaults resets the phrase lists to the 150 built-in phrases and keeps your embedding settings. If a stored configuration cannot be loaded at all, it replaces it entirely; re-enter the embedding provider, model, and storage afterward.

#### Choosing how much conversation to embed

semantic.message_history_count (default 1) sets how many recent user messages are embedded together. More history helps short follow-ups like "and make it faster", but dilutes the latest message and embeds more tokens.

## LLM classifier

A chat model you choose reads each request with a classification prompt and replies with a tier. There are no phrases to write. It is the slowest classifier: every request it classifies waits for a full chat completion before it is routed.

* Prompt. llm.prompt (Classification prompt in the dashboard) replaces the shipped guidance, up to 4,000 characters. Bifrost always appends a fixed section with the tier names and the response format, so your edits cannot break parsing. An empty prompt uses the shipped default, which GET /api/routing/model-routers/defaults returns as llm_default_prompt.
* llm.message_history_count (default 1, range 1 to 10): how many recent user messages it sees, oldest first.
* llm.timeout (default 4s): a request that times out gets no tier, unless session state has one.
* Cost. Use a small, fast model. Its usage is recorded under bifrost_routing_llm_*, and is also recorded against virtual-key budgets when llm.count_toward_budgets is set (record-only, never enforced).

LLM-classified requests have no complexity_score, since a chat completion has no similarity score.

## Fallback classifiers

When Semantic produces no tier (no confident match, or the classifier is unavailable or times out), a fallback can answer. Set semantic.fallback to decision or llm. Each reads recent user messages through its own history setting (decision.previous_message_count or llm.message_history_count), which can differ from semantic.message_history_count, so the fallback may see more or fewer messages than Semantic embedded.

#### Decision model fallback classifier

Uses the same decision settings and tier guidance as the primary decision model. In the dashboard, the guidance appears as Fallback Tier Guidance on the Semantic configuration. If the decision model also produces no tier, the request keeps its model unless session state supplies a tier.

#### LLM fallback classifier

The LLM classifier answers only the requests Semantic could not classify, with the same llm settings and prompt (Fallback Classification Prompt in the dashboard).

> [!WARNING]
>
> Every request that reaches the LLM fallback waits for a full chat completion before it is routed. Use a small, fast model and cap the wait with llm.timeout.
