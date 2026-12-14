---
title: "Compatibility Plugin: 4. Decision-to-Responses Emulation"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/compat-plugin.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Compatibility Plugin: 4. Decision-to-Responses Emulation."
relates_to:
  - by-subject/bifrost/features/bifrost-features-compat-plugin.md
  - by-subject/bifrost/features/bifrost-features-compat-plugin-2.md
  - by-subject/bifrost/features/bifrost-features-compat-plugin-4.md
---

# Compatibility Plugin

> Source: https://docs.getbifrost.ai/features/compat-plugin.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Compatibility Plugin: 4. Decision-to-Responses Emulation.

## 4. Decision-to-Responses Emulation

Decision requests (/v1/decisions, /openai/v1/decisions, /typesafe/v1/systemone) are served natively only by decision models. With this setting off, a decision request for any other model, such as openai/gpt-4o, fails with HTTP 400 and code unsupported_operation:

```text theme={null}
decisions is not supported by openai provider
```

With convert_decision_to_responses on, Bifrost instead:

1. Checks whether the model is a native decisions model: its supports_decisions datasheet entry, or without one the models Bifrost recognizes by name:
   * OpenAI's gpt-6-luna family on openai and azure (another provider hosting it, such as OpenRouter, serves it as a chat model)
   * Typesafe's typesafe/ models, and every model on the typesafe provider
   * clef models (clef, clef-flash, clef-omni, by bare name or @cf/cloudflare/ ID) on cloudflare
   * pplx-decider-* on perplexity
   * decision-models/* on baseten
   * gemini-decision-* (Gemini Decision models) on gemini; other Gemini models, such as gemini-3-flash, are emulated
   * nimble, tev1, clef, clef-flash, and laya (any tag) on ollama
   * Microsoft-Decision-1 on azure
   * ai_decide and System One models (system.ai.openjev-* and system.ai.typesafeai-jev-*) on databricks
2. If it is, calls the provider's decisions endpoint without any conversion
3. If not, encodes the questions as a forced function tool, sends the input to the model's Responses API, and maps the call's arguments back to typed answers

Why it breaks custom providers. The check relies on the model catalog, which has no entries for custom providers. With the setting on, a custom provider serving decisions, such as [Laya or Nimble](by-subject/bifrost/providers/bifrost-providers-self-hosted-decision-models.md) on the Typesafe base format, or gpt-6-luna behind a custom provider on the OpenAI base format, is emulated through a Responses API it may not serve instead of answered natively. This applies to Complexity Router classification too.

## 4. Decision-to-Responses Emulation (cont. 1)

We recommend keeping this setting off and sending decisions to a model that serves them natively. An emulated answer is a chat model's guess, not a calibrated judgment, and it costs a full chat call.

Behavior notes:

* The check runs on every attempt, fallbacks included.
* An emulated response reports extra_fields.converted_request_type: "responses" and is billed as the chat call it is.
* A request with an image or other non-text part is rejected, as are passthrough extra params (x-bf-passthrough-extra-params).
* Per request, the header x-bf-compat: ["convert_decision_to_responses"] turns it on for that request only.
* In the Go SDK, it is on when the compat plugin is registered with compat.Config{ConvertDecisionToResponses: true}.
