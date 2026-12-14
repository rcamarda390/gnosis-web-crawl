---
title: "Interactions API: Billing"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/genai-sdk/interactions.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Interactions API: Billing."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-interactions.md
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-interactions-5.md
---

# Interactions API

> Source: https://docs.getbifrost.ai/integrations/genai-sdk/interactions.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Interactions API: Billing.

## Billing

A run that finishes during the create is billed on the create, like any other request. Google stores a run by default and repeats its full usage on every read, so Bifrost never bills a get, a replayed stream or a cancel, and their tokens do not count against rate limits. A background run is billed once, when the first read finds it finished, under the request that created it. If nobody reads it again, Bifrost polls it with the key that created it. A streamed background create that closes while the run is still going reports the run on its last event, so the run is billed the same way. That create's own row carries no usage. A client that disconnects before the stream ends is the exception: the request is cancelled before the run is reported, so Bifrost neither polls nor bills it. This is the same accounting [GenAI passthrough](by-subject/bifrost/integrations/bifrost-integrations-passthrough.md) uses.

Usage follows Google's own billing. total_tool_use_tokens, the tokens a code run or a fetched page feeds back to the model, count as input tokens, so input and output add up to total_tokens. Google Search runs in grounding_tool_count are charged the per-query search fee: one unit per query on Gemini 3 and later, one per grounded request on older models.

## Limitations

* Listing interactions (Vertex only) is not a typed route; use /genai_passthrough.
* google_maps and processing steps have no Responses item. On /v1/responses they stay under provider_extra_fields.steps, and a translated /genai request refuses a google_maps tool.
* A translated computer_use tool that sets excluded_predefined_functions or enable_prompt_injection_detection returns 400, because another provider would not honor it.
* place_citation and the speech annotations have no Responses annotation and are not mapped.
* A retrieved interaction (GET /v1/responses/{id}) returns the model's call to a client tool search as a plain function_call, because the read has no request to name the search tool.
