---
title: "Routers: Decision model classifier (cont. 6)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers: Decision model classifier (cont. 6)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers.md
  - by-subject/bifrost/features/bifrost-features-routers-12.md
  - by-subject/bifrost/features/bifrost-features-routers-14.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers: Decision model classifier (cont. 6).

## Decision model classifier (cont. 6)

* decision.previous_message_count (default 1, range 0 to 5): earlier user messages sent with the current one, so a follow-up like "and make it faster" keeps its context. Assistant replies are never sent.
* decision.timeout (default 1.5s): the wait for each decision call. The call runs on the request path, so its latency is added to every request it classifies. Typesafe Jev usually answers in 600-800 ms.
* decision.min_confidence (default 0, range 0 to 1): the confidence an answer must reach to publish its tier. An answer below it behaves like a failed call: no tier is published unless session state supplies one, the request stays on its original model, and the log records complexity_mechanism=skipped. The call is still billed. Bifrost applies this itself, so it works with every decision model and is not sent to the provider. A reported confidence is used as is. If it is missing, Bifrost derives one from the tier probabilities as (3 × top probability − 1) / 2, shown as (derived from probabilities) in the log; an answer with neither is kept. Confidence scales differ between models, so tune the value per model: start low and compare the confidence= values in your logs before raising it. On [vLLM](by-subject/bifrost/providers/bifrost-providers-supported-providers-vllm.md), a next-token read can report confidence far below its top probability.
* Cost. Decision calls count toward the request's cost and budgets, under the model that answered, including as the semantic fallback. They are priced from the model's decision rates, or its chat rates when it has none. A model with a variable price, or a self-hosted model with no price, records \$0 unless you add a [pricing override](by-subject/bifrost/providers/bifrost-providers-custom-pricing.md).

## Semantic classifier

Semantic embeds the latest user message (or the last semantic.message_history_count user messages) and takes the tier of the nearest reference phrase. System prompts and assistant replies are never embedded. The embedding call times out after 1.5s by default.

No tier is produced when the embedding fails or times out, or when the nearest phrase scores below min_similarity (default 0, which accepts the nearest match). A configured fallback can then answer.

#### Reference phrases

Reference phrases are example requests labeled with a tier; they are all Semantic knows about each tier. Bifrost ships 150 defaults (50 per tier), spread across use cases and writing styles so the classifier learns the requested work rather than the topic or length.

> [!TIP]
>
> The defaults are a starting point. Add phrases drawn from your users' real prompts: a few domain-specific phrases per tier usually improve routing more than any other tuning. Each router has its own phrases, so a router for one team can use phrases written from that team's traffic.

When writing your own phrases:

* Each phrase's tier must be derivable from its own text. "Summarize these notes" is fine; "yes, go with option 2" has no defensible tier on its own.
* Keep phrases short and prototypical. A long, hyper-specific phrase mostly matches near-identical requests.
* Balance surface form across tiers. If most Complex phrases are questions, every question routes to Complex. Mix questions, imperatives, terse and detailed phrasing in every tier.

Limits. Every tier needs at least one phrase, each phrase is at most 2,000 characters, and the three lists together hold at most 750 phrases, counted after trimming, lowercasing, and removing duplicates within a tier. The same phrase cannot appear in two tiers.
