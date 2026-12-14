---
title: "Interactions API: Which provider runs the request (cont. 1)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/genai-sdk/interactions.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Interactions API: Which provider runs the request (cont. 1)."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-interactions.md
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-interactions-3.md
---

# Interactions API

> Source: https://docs.getbifrost.ai/integrations/genai-sdk/interactions.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Interactions API: Which provider runs the request (cont. 1).

## Which provider runs the request (cont. 1)

Any other provider. A request that holds something only Google serves, such as an agent or an image response_format, returns 400 on any other provider, also when a routing rule or a fallback picks it. Otherwise Bifrost converts the request to the Responses API, runs it on that provider, and renders the answer as an Interaction: model text as a model_output step with its citations as annotations, reasoning as a thought step, tool calls as function_call steps with status requires_action. A web search, code run, web fetch, file search or MCP call the provider ran itself comes back as the matching call and result steps (google_search_call and google_search_result, and so on), and its search count as grounding_tool_count. A stream comes back as interaction.created, step.start, step.delta, step.stop and interaction.completed events. Fields only Google understands (agent, agent_config, environment, environment_id, webhook_config, max_total_tokens, and a response_format with any entry that is not text, such as audio or a text and audio list) return 400 on this path rather than being dropped. A fallback from Gemini to another provider takes this path automatically. Because that attempt would drop them, a Gemini or Vertex request that lists a fallback outside Google's family is refused up front, before the first attempt, when it carries those Google-only fields, declares a tool another provider cannot run (such as google_maps), or replays Google's built-in tool steps (google_search_call, code_execution_result, and so on). Fallbacks that stay on Gemini and Vertex are unaffected. A fallback written without a provider prefix runs on the provider the request's model names, so openai/gpt-4o-mini with fallbacks: ["gpt-4o"] falls back to openai/gpt-4o. When model has no prefix either, the fallback runs on the provider the list above picks for the request. Write the prefix out when in doubt.

## Examples

> [tab] Python
>
> ```python theme={null}
> from google import genai
> from google.genai.types import HttpOptions
>
> client = genai.Client(
>     api_key="<YOUR-BIFROST-VIRTUAL-KEY>",
>     http_options=HttpOptions(base_url="http://localhost:8080/genai"),
> )
>
> first = client.interactions.create(model="gemini-3-flash-preview", input="Remember the number 42.")
> second = client.interactions.create(
>     model="gemini-3-flash-preview",
>     input="Which number did I ask you to remember?",
>     previous_interaction_id=first.id,
> )
> print(second.output_text)
>
> # The same call on another provider, through the same SDK
> other = client.interactions.create(model="openai/gpt-4o-mini", input="Say hi")
> ```

> [tab] cURL
>
> ```bash theme={null}
> curl http://localhost:8080/genai/v1beta/interactions \
>   -H "Content-Type: application/json" \
>   -H "x-bf-vk: <YOUR-BIFROST-VIRTUAL-KEY>" \
>   -d '{"model": "gemini-3-flash-preview", "input": "Remember the number 42."}'
>
> # Background Deep Research run, then poll it
> curl http://localhost:8080/genai/v1beta/interactions \
>   -H "Content-Type: application/json" \
>   -H "x-bf-vk: <YOUR-BIFROST-VIRTUAL-KEY>" \
>   -d '{"agent": "deep-research-preview-04-2026", "input": "Survey river restoration projects in Europe.", "background": true}'
> curl http://localhost:8080/genai/v1beta/interactions/<id> \
>   -H "x-bf-vk: <YOUR-BIFROST-VIRTUAL-KEY>"
> ```

The client's Api-Revision header goes upstream unchanged.
