---
title: "Fireworks: Anthropic-Compatible Endpoints (optional)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/fireworks.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Fireworks: Anthropic-Compatible Endpoints (optional)."
relates_to: ["bifrost-providers-supported-providers-fireworks", "bifrost-providers-supported-providers-fireworks-3"]
---

# Fireworks

> Source: https://docs.getbifrost.ai/providers/supported-providers/fireworks.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Fireworks: Anthropic-Compatible Endpoints (optional).

## Anthropic-Compatible Endpoints (optional)

Fireworks exposes an Anthropic-compatible Messages endpoint (`/v1/messages`) alongside its default OpenAI-compatible APIs. Setting `use_anthropic_endpoints` routes Chat Completions and the Responses API through that endpoint instead. Text Completions and Embeddings are unaffected and always use their OpenAI-compatible endpoints.

Authentication does not change between the two modes: Bifrost sends `Authorization: Bearer <key>` either way.

The setting can be configured per key, and overridden per model alias:

* **Key-level** - Sets the default endpoint mode for every request made with that key.
* **Alias-level** - Overrides the key-level default for a single alias, so one key can serve some aliases through the OpenAI-compatible endpoints and others through the Anthropic-compatible endpoint.

If neither is set, requests fall back to Fireworks' OpenAI-compatible endpoints.

<Tabs>
  <Tab title="Web UI">
    On the key form, toggle **Use Anthropic Endpoints** (off by default). To override this for a specific alias, open that alias's expanded row in the deployments table and toggle **Use Anthropic endpoints** under **Fireworks overrides**, which takes priority over the key-level setting for that alias only.
  </Tab>

  <Tab title="API">
    The `use_anthropic_endpoints` boolean is part of the same key payload used by [Provider Keys Management](https://docs.getbifrost.ai/api-reference/providers/create-a-key-for-a-provider), and the alias payload for that key's `models` entries.
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "fireworks": {
          "keys": [
            {
              "name": "fireworks-key-1",
              "value": "env.FIREWORKS_API_KEY",
              "models": [
                "*"
              ],
              "weight": 1.0,
              "use_anthropic_endpoints": true
            }
          ]
        }
      }
    }
    ```

## Anthropic-Compatible Endpoints (optional) (cont. 1)

    To override this per-alias (for example, on a virtual key's model config), set `use_anthropic_endpoints` alongside the alias's `model_id`:

    ```json theme={null}
    {
      "model_id": "accounts/fireworks/models/deepseek-v3p2",
      "use_anthropic_endpoints": false
    }
    ```

    | Field | Type | Required | Description |
    | - | - | - | - |
    | `use_anthropic_endpoints` | boolean | No | Routes chat completions and responses requests through Anthropic-compatible endpoints. Default: `false`. |
  </Tab>
</Tabs>

<Warning>
  Anthropic's server and client tools (`web_search`, `web_fetch`, `code_execution`, `computer`, `bash`, `memory`, `text_editor`, `tool_search`, `mcp_toolset`) run on Anthropic-operated infrastructure and do not exist on this endpoint. Bifrost drops them from the request rather than letting Fireworks reject the whole call. Your own function tools are never affected.

  This matters most for clients that enable a built-in web search by default. Codex is one: forwarding its `web_search` tool made Fireworks answer `tools: server-side web search ("web_search_20250305") is not supported on this endpoint`.
</Warning>

***

## 1. Chat Completions

Fireworks chat completions use the standard OpenAI-compatible wire format.

## Fireworks-specific handling

* `prediction` is preserved and forwarded.
* Bifrost maps `prompt_cache_key` to Fireworks `prompt_cache_isolation_key` for chat-completion cache isolation.
* Assistant `reasoning_content` is preserved for Fireworks chat-completion models that support reasoning history.

## Filtered Parameters

For Fireworks chat completions, Bifrost removes or rewrites a small set of OpenAI-specific fields before sending the request upstream:

* `prompt_cache_key` is mapped to Fireworks `prompt_cache_isolation_key`
* `prompt_cache_retention` is removed
* `verbosity` is removed
* `store` is removed
* `web_search_options` is removed
