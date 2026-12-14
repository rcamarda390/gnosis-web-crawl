---
title: "Baseten: 6. Decisions (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/baseten.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Baseten: 6. Decisions (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-baseten.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-baseten-4.md
---

# Baseten

> Source: https://docs.getbifrost.ai/providers/supported-providers/baseten.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Baseten: 6. Decisions (cont. 1).

## 6. Decisions (cont. 1)

* predicate, choice and score questions become System One's noul, choice and score. box questions aren't supported and come back as Baseten's 400. A request can have at most 255 choices per question, 2 to 10 score levels, and 512 options in total, where each predicate counts as two.
* Text and structured input are sent as the state unchanged. A message input is sent as {"messages": [...]}, because Baseten reads a top-level array as data rather than a conversation. Only user and assistant roles are accepted, and a message without a role is sent as user. Any other role fails before reaching Baseten.
* Images go inline as input_image parts on user messages, as a base64 PNG, JPEG or WebP data URL or an HTTPS URL on Amazon S3, Google Cloud Storage or Azure Blob Storage, up to 16 per request. An image detail other than auto is dropped, since Baseten accepts only auto. Images on assistant messages, more than 16 images, images sent by reference (with an id), and tool calls or outputs in the input fail before reaching Baseten. Bifrost passes images to every decision model, but Baseten trained elephant-1 and mammoth-1 on text only, so they may not read an image reliably.
* Baseten's service_tier (flex or priority) and max_len are sent when the request carries them as extra params with x-bf-passthrough-extra-params: true.

Bifrost sends Decisions to Model APIs and ignores an alias deployment_url, even though Baseten also offers decision models as dedicated deployments. With the [compat plugin's](by-subject/bifrost/features/bifrost-features-compat-plugin.md) convert_decision_to_responses on, decision-models/ models still go to Baseten's endpoint, and any other Baseten model is emulated through the Responses API.

## 7. List Models

Bifrost lists models from Model APIs' /models for each key, plus the aliases configured on the key. Dedicated deployments appear through their aliases.

## 8. Errors and retries

Baseten returns 529 when a model is overloaded. Bifrost treats it as transient, so it is retried with the provider's backoff settings when network_config.max_retries is above 0. max_retries defaults to 0, so set it before relying on retries; see [Retries and fallbacks](by-subject/bifrost/features/bifrost-features-retries-and-fallbacks.md). Other errors keep their status code and message.

## Baseten through Hugging Face

Hugging Face's inference router also reaches Baseten-hosted models, as huggingface/baseten/<model>. That path uses your Hugging Face token and Hugging Face's model IDs. The baseten provider calls Baseten directly with a Baseten API key, and it is the only way to reach your dedicated deployments.

If you set up Baseten earlier as a custom provider named baseten, that name now belongs to this provider. The dashboard offers to rename the custom one so both can exist side by side.
