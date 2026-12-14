---
title: "Interactions API: Tool search (cont. 2)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/genai-sdk/interactions.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Interactions API: Tool search (cont. 2)."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-interactions.md
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-interactions-4.md
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-interactions-6.md
---

# Interactions API

> Source: https://docs.getbifrost.ai/integrations/genai-sdk/interactions.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Interactions API: Tool search (cont. 2).

## Tool search (cont. 2)

A run that stops at a checkpoint (requires_continuation) comes back incomplete, with incomplete_details.reason set to requires_continuation and the token under provider_extra_fields.continuation_token. To carry on, send it back with previous_response_id. On /v1/responses, put continuation_token at the top level of the body. On /openai/v1/responses, put it under extra_params and send x-bf-passthrough-extra-params: true, since that route forwards extra_params only with the header.

An agent that runs in a sandbox, such as Antigravity, returns the sandbox id under provider_extra_fields.environment_id. To reuse the sandbox, send that id as environment with previous_response_id, in the same place as continuation_token.

Google applies model settings to models only. On an agent, max_output_tokens, temperature, seed, stop, a reasoning effort, and a tool_choice other than auto return 400. The API has no top_p, so a value other than 1 returns 400 on models and agents. A reasoning summary becomes agent_config.thinking_summaries on Deep Research and returns 400 on other agents.

previous_response_id, and the id of a get, cancel, delete or input-items list, must name an interaction. A resp_... id comes from a Gemini turn that ran on generateContent, or from a run with store: false, which Google gives no id. Neither stores anything to continue from, so Bifrost returns 400 instead of sending it to Google. A conversation you want to continue has to start on Interactions: with background, an agent, or the /genai interactions route.

A function_call_output has no name in the Responses API, and Google requires one. Bifrost takes it from the matching function_call in your input, or reads it once from the previous interaction when you continue with previous_response_id. Send name on the output to skip that read.

## Tool search (cont. 3)

Google puts an event_id on some events of a background stream, and the chunk for that event carries it. To resume the stream, pass the last one you read as last_event_id on GET /v1/responses/{id}?stream=true.

Input items list newest first and 20 to a page by default, as in the Responses API. Pass order=asc for the run's own order and limit for another page size.

## Vertex

Vertex serves the API under v1beta1 and refuses API keys, so the Vertex key needs service-account credentials. Bifrost sends each call to the key's own project and region. When several keys are configured, a path's project and location choose a key for them, and a get, cancel or delete skips keys in a region that does not serve Interactions unless you name the key. Google keeps a run in the project and location that made it. When a turn with previous_interaction_id could go to keys in more than one, Bifrost reads the previous run first to find which keys reach it. A model alias that sets a project or region overrides the key's, so a key set to global can still reach a regional endpoint through an alias. Google serves Interactions in global, us and eu only, so a key pinned to a single region, such as us-central1, gets Google's error. A key with only an API key is refused. Gemini models older than Gemini 3 are refused by Vertex Interactions.
