---
title: "Interactions API: From the Responses API"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/genai-sdk/interactions.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Interactions API: From the Responses API."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-interactions.md
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-interactions-2.md
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-interactions-4.md
---

# Interactions API

> Source: https://docs.getbifrost.ai/integrations/genai-sdk/interactions.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Interactions API: From the Responses API.

## From the Responses API

POST /v1/responses with a gemini/ or vertex/ model runs on Interactions instead of generateContent when the request needs something only Interactions has:

* previous_response_id, sent as previous_interaction_id
* background: true
* an agent as the model, such as gemini/deep-research-preview-04-2026. For an agent you host under your own name, repeat the name in a top-level agent field: {"model": "gemini/data-analyst", "agent": "data-analyst"}. An agent that does not match the model is ignored
* a tool_search tool that Google runs (see Tool search)

Every other Responses request keeps using generateContent. The response id is the interaction id, so GET, DELETE and POST .../cancel on /v1/responses/{id}?provider=gemini read, delete and cancel the run. Input items come from the run's own input steps. The OpenAI SDK route (/openai/v1/responses) and Responses over WebSocket go through the same check.

Google runs built-in tools itself and reports each run as a call step and a result step. Bifrost turns each pair into the Responses item for that tool, so the output looks the same as a search or code run on any other provider:

| Interactions steps | Responses item |
| - | - |
| google_search_call + google_search_result | web_search_call with the queries |
| code_execution_call + code_execution_result | code_interpreter_call with the code and its output as logs |
| url_context_call + url_context_result | one web_fetch_call per URL, failed for a URL Google could not read |
| mcp_server_tool_call + mcp_server_tool_result | mcp_call with the server label, tool name, arguments and output |
| file_search_call + file_search_result | file_search_call |

## From the Responses API (cont. 1)

url_citation and file_citation annotations on Google's text become Responses annotations, and a stream sends them as response.output_text.annotation.added events. Spoken output is an input_audio block, as on generateContent. google_maps and processing steps have no Responses item and stay under provider_extra_fields.steps.

A Responses mcp tool becomes Google's mcp_server tool. Google runs the server's tools itself with no approval step, so the tool must set require_approval: "never" (the Responses default is always), and its allowed_tools must name tools rather than filter them; anything else returns 400. A tool_choice with allowed_tools must name each tool, so a built-in tool entry such as {"type": "web_search"} returns 400 rather than lifting the restriction. A tool_choice that forces a built-in tool, such as {"type": "file_search"}, returns 400 for the same reason. A web_search tool's search_content_types (text, image) becomes Google's search_types.

A Responses mcp tool's authorization token reaches the server as an Authorization: Bearer header, unless headers already sets Authorization.

A file_search tool sends its vector_store_ids as Google's file_search_store_names and max_num_results as top_k. Google has no equivalent of filters or ranking_options, so a tool that sets either returns 400 rather than searching documents the filter would exclude. The file_search_result entries come back as the file_search_call item's results, with each native entry kept whole under attributes.

A restriction Google cannot apply returns 400 instead of being dropped: domain filters on web_search and web_fetch, and an empty allowed_tools list on an mcp tool. Google's search widget markup is under provider_extra_fields.search_suggestions.

A Responses computer_use_preview tool becomes Google's computer_use tool. Its environment maps to browser, mobile or desktop.

## From the Responses API (cont. 2)

When you replay a stateless conversation, built-in tool items from an earlier turn are left out of the input. Google ran them and has nothing to replay them from.
