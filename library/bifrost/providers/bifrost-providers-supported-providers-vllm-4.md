---
title: "vLLM: Decisions (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vllm.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use vLLM: Decisions (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vllm.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vllm-3.md
---

# vLLM

> Source: https://docs.getbifrost.ai/providers/supported-providers/vllm.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use vLLM: Decisions (cont. 1).

## Decisions (cont. 1)

* Limits are vLLM's, and the option limit depends on the model. A chat model answering through next-token reads labels a choice's options A to Z, so it takes at most 26; vLLM documents up to 255 options for Decision 3.0 models (vllm-sr/d3). A score takes 2 to 10 levels with distinct descriptions, and a request at most 64 questions. Each violation comes back as vLLM's own 400, naming the question (question 'many': at most 26 options for this model). A level without a description is sent as its label so levels stay distinct.
* Images in input_image parts are sent in vLLM's top-level images array, which every question shares. Whether the model reads them depends on the checkpoint and the vLLM version; a model that does not returns 400 this model does not take image inputs. Images sent by reference (TypeSafe assets) are rejected by Bifrost with a 400, because vLLM would ignore them and answer without the image.
* An empty input is rejected by Bifrost with a 400: vLLM answers a null state with a near coin flip.
* Confidence depends on how the model is read. A next-token read reports vLLM's p_top · label_mass, not TypeSafe's formula, and label mass can be far below 1, so threshold on probability rather than confidence there. Clef-Omni, and Clef-Flash on vLLM builds after v0.32.0, answer in one pooling read that reports label_mass as 1 and confidence as the chosen option's probability; on v0.32.0 Clef-Flash is read token by token. The engine's diagnostics (label mass per question) and id are in the raw response.
* Usage is vLLM's. A chat model answering through next-token reads counts one output token per question; a pooling read (Clef-Omni, and Clef-Flash after v0.32.0) reports output_tokens as 0.
* A model vLLM does not serve returns its 404, which names the valid aliases. A key needs vllm_key_config.url; the key's model_name routes requests for that model to that server.

## Decisions (cont. 2)

Decisions are never emulated on vLLM: with convert_decision_to_responses on, requests still go to /v1/systemone. vLLM's own OpenAI-shaped /v1/decisions route is not used.

## Caveats

> [accordion] Per-key BaseURL Required
>
> Severity: High
> Behavior: vLLM resolves request routing from vllm_key_config.url.
> Impact: Requests fail without vllm_key_config.url, even if a provider-level network_config.base_url is present.

> [accordion] Reasoning effort is not remapped by model name
>
> Severity: Low
> Behavior: Unlike hosted OpenAI, Bifrost does not rewrite xhigh to high for vLLM based on the checkpoint name.
> Impact: Send the effort values your loaded model actually supports. A value OpenAI would coerce (for example xhigh on a non-GPT-5.2 name) is forwarded unchanged and may 400 if that checkpoint rejects it.

> [accordion] Error responses with HTTP 200
>
> Severity: Low\
> Behavior: vLLM may return HTTP 200 with an error payload (e.g. {"error": {"code": 404, "message": "..."}}) instead of 4xx/5xx.\
> Impact: Bifrost normalizes these into standard error responses so clients see consistent error handling.
