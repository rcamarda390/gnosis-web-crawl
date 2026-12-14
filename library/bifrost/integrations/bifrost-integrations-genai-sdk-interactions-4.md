---
title: "Interactions API: Tool search"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/genai-sdk/interactions.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Interactions API: Tool search."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-interactions.md
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-interactions-3.md
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-interactions-5.md
---

# Interactions API

> Source: https://docs.getbifrost.ai/integrations/genai-sdk/interactions.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Interactions API: Tool search.

## Tool search

Google's [tool retrieval](https://aistudio.google.com/docs/tool-retrieval) lets the model search a large tool list and load only the definitions it needs. It runs on Interactions only, on Gemini 3.6 and later. A Responses request uses it the way it uses OpenAI's hosted tool search:

```json theme={null}
{
  "model": "gemini/gemini-3.8-flash",
  "input": "What is 100 USD in EUR?",
  "tools": [
    {"type": "tool_search"},
    {"type": "function", "name": "convert_currency", "description": "Convert an amount from one currency to another.", "defer_loading": true, "parameters": {"type": "object", "properties": {"amount": {"type": "number"}, "from": {"type": "string"}, "to": {"type": "string"}}}},
    {"type": "mcp", "server_label": "weather", "server_url": "https://example.com/mcp", "require_approval": "never", "defer_loading": true}
  ]
}
```

defer_loading reaches Google on function and mcp tools. Google's search shows up in the output as a tool_search_call item, which names what the model looked for, and a tool_search_output item, which lists the definitions it loaded. Both have execution: "server". A turn can hold several searches, and a search that matches nothing can be followed by text, so check each item's type and run only the function_call items. Each search item carries Google's signature as encrypted_content. To replay a stateless conversation (store: false), send the items back unchanged, since Google refuses a deferred tool call whose search it cannot verify. A tool_search_call with no encrypted_content, such as one OpenAI ran, is left out of the input.

A request that defers tools without a tool_search gets one added on a model that serves tool retrieval, because Google refuses defer_loading on its own. Without previous_response_id, such a request stays on generateContent, where Bifrost runs the search itself. On a model older than Gemini 3.6, deferred tools load up front.

## Tool search (cont. 1)

For a search your application runs, send {"type": "tool_search", "execution": "client", "name": "...", "description": "...", "parameters": {...}}. Bifrost sends it to Google with its name, tool_search if you leave the name out. The model's call to it comes back as a tool_search_call item with execution: "client". Answer with a tool_search_output item that has the same call_id, execution: "client", and the definitions to load in tools, and Bifrost sends that to Google as the function_result. Google refuses defer_loading next to a client search, so with one the deferred tools load up front. A client search alone does not move a request to Interactions; send it with previous_response_id or on the /genai route.

Google refuses a tool_choice that names a function tools does not list, so a function your search loaded is also declared when tool_choice forces it or lists it in allowed_tools. Name it as your search returned it: a function of a namespace by its own name, unless two loaded namespaces have one by that name, which returns 400. Vertex does not take a list of functions as a search result. There, every function your search loaded is declared, and the result goes to Vertex as text.

Each server-side search is an extra model call. Google reports its prompt tokens in total_tool_use_tokens, and Bifrost bills them as input tokens. On /genai/v1beta/interactions the body goes to Gemini and Vertex as you sent it, including short_description. For another provider, tool_search, defer_loading and the search steps in the input are translated, and short_description is dropped. Google does not document tool retrieval on Vertex, but gemini-3.6-flash and gemini-3.7-flash serve it there.
