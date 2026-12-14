---
title: "Decisions"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/decisions.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Decisions."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions-2.md
---

# Decisions

> Source: https://docs.getbifrost.ai/quickstart/gateway/decisions.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Decisions.

> Ask questions about some input and get typed answers using /v1/decisions.

Decision models answer typed questions about an input: the probability that something is true, which option fits, or where it lands on a rubric. Send an input and a list of questions; you get back one typed answer per question, in order.

## Endpoints

Bifrost serves decisions on three routes. Each one reaches every decision provider below; they differ only in the request and response shape, so pick the one that matches your client.

| Route | Shape | Use it from | Bare model name goes to |
| - | - | - | - |
| POST /v1/decisions | Bifrost's unified shape (this page) | curl, any HTTP client, the [Go SDK](by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-decisions.md) | A configured provider that serves it, picked by routing rules or the model catalog |
| POST /openai/v1/decisions | OpenAI's Decisions API | [OpenAI SDKs](by-subject/bifrost/integrations/bifrost-integrations-openai-sdk-overview.md) | openai |
| POST /typesafe/v1/systemone | TypeSafe's System One API | [TypeSafe SDK](by-subject/bifrost/integrations/bifrost-integrations-typesafe-sdk.md) | typesafe |

## Providers

Write models as provider/model to pick the provider explicitly. Switching providers only changes model.

| Provider | Example models | Bifrost endpoint | Images |
| - | - | - | - |
| [TypeSafe](by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe.md) | typesafe/jev-latest, typesafe/jev-1.14.0 | /v1/decisions, or /typesafe/v1/systemone (TypeSafe's native API) | Yes, by reference (see Images by Reference) |
| [OpenAI](by-subject/bifrost/providers/bifrost-providers-supported-providers-openai.md) | openai/gpt-6-luna | /v1/decisions, or /openai/v1/decisions (OpenAI's native API) | Yes |
| [OpenRouter](by-subject/bifrost/providers/bifrost-providers-supported-providers-openrouter.md) | openrouter/~typesafe/jev-latest | /v1/decisions | Depends on the model |
| [Cloudflare](by-subject/bifrost/providers/bifrost-providers-supported-providers-cloudflare.md) | cloudflare/clef, cloudflare/clef-flash, cloudflare/clef-omni | /v1/decisions | Yes |
| [Perplexity](by-subject/bifrost/providers/bifrost-providers-supported-providers-perplexity.md) | perplexity/pplx-decider-v1.1-27b, perplexity/pplx-decider-v1-27b | /v1/decisions | Yes |
| [Baseten](by-subject/bifrost/providers/bifrost-providers-supported-providers-baseten.md) | baseten/decision-models/baseten-joey-2b-latest, baseten/decision-models/baseten-elephant-9b-latest, baseten/decision-models/baseten-mammoth-27b-latest | /v1/decisions | Yes, inline |
| [Gemini](by-subject/bifrost/providers/bifrost-providers-supported-providers-gemini.md) | gemini/gemini-decision-1 | /v1/decisions | Yes, plus audio, video, and PDF files |
| [Fireworks](by-subject/bifrost/providers/bifrost-providers-supported-providers-fireworks.md) | fireworks/accounts/fireworks/models/rune | /v1/decisions | No |
| [Ollama](by-subject/bifrost/providers/bifrost-providers-supported-providers-ollama.md) | ollama/nimble, ollama/clef-flash, ollama/tev1:0.8b | /v1/decisions | Yes, base64 only |
