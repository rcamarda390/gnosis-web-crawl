---
title: "Routers: Choosing a classifier"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers: Choosing a classifier."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers.md
  - by-subject/bifrost/features/bifrost-features-routers-8.md
  - by-subject/bifrost/features/bifrost-features-routers-10.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers: Choosing a classifier.

## Choosing a classifier

| | Decision model | Semantic | LLM classifier |
| - | - | - | - |
| How it decides | A decision model reads the request and picks the tier whose definition, signals, and examples fit it best | The request is embedded and takes the tier of its nearest reference phrase | A chat model reads the request with a classification prompt and replies with a tier |
| What you maintain | Nothing to start. Optionally, a definition plus up to 12 signals and 12 examples per tier | Reference phrases for each tier (150 shipped, up to 750) | Nothing to start. Optionally, the classification prompt |
| Requires | A provider serving the decision model: [Typesafe](by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe.md) by default; [OpenAI](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md), [Gemini](by-subject/bifrost/providers/bifrost-providers-supported-providers-gemini.md), [OpenRouter](by-subject/bifrost/providers/bifrost-providers-supported-providers-openrouter.md), [Cloudflare](by-subject/bifrost/providers/bifrost-providers-supported-providers-cloudflare.md), [Perplexity](by-subject/bifrost/providers/bifrost-providers-supported-providers-perplexity.md), [Ollama](by-subject/bifrost/providers/bifrost-providers-supported-providers-ollama.md), [Azure](by-subject/bifrost/providers/bifrost-providers-supported-providers-azure.md), or [Databricks](by-subject/bifrost/providers/bifrost-providers-supported-providers-databricks.md) for their decision models; or a [custom provider](by-subject/bifrost/providers/bifrost-providers-self-hosted-decision-models.md) for Laya or Nimble | An embedding provider and model with an enabled key; optionally a vector store | A chat model with an enabled key |
| Per-request cost | One decision call (Typesafe Jev typically 600–800 ms) | One embedding call plus a vector lookup, usually much faster than a decision call | One chat completion, the slowest of the three |

## Choosing a classifier (cont. 1)

| | Decision model | Semantic | LLM classifier |
| - | - | - | - |
| Warmup | None | Reference phrases are embedded in the background after each change | None |
| Handles unseen request shapes | Yes: it judges the work, not similarity to a known phrase | Only as well as your phrases cover them; can fall back to the decision model or an LLM | Yes, as well as the chat model follows the prompt |
| Best when | You want good tiers without curating data, or your traffic is too varied to cover with phrases | Your traffic is predictable, latency matters most, and you want exact control through examples | You want to describe the tiers in your own words and can afford a chat completion per request |

You can combine them. Run Semantic as the primary classifier and set the decision model as its fallback, so it answers only the requests that no phrase matches confidently.
