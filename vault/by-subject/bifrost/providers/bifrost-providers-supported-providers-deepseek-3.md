---
title: "DeepSeek: Anthropic-Compatible Endpoints (optional) (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/deepseek.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use DeepSeek: Anthropic-Compatible Endpoints (optional) (cont. 1)."
relates_to: ["bifrost-providers-supported-providers-deepseek", "bifrost-providers-supported-providers-deepseek-2", "bifrost-providers-supported-providers-deepseek-4"]
---

# DeepSeek

> Source: https://docs.getbifrost.ai/providers/supported-providers/deepseek.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use DeepSeek: Anthropic-Compatible Endpoints (optional) (cont. 1).

## Anthropic-Compatible Endpoints (optional) (cont. 1)

    ```json theme={null}
    {
      "model_id": "deepseek-v4-flash",
      "use_anthropic_endpoints": false
    }
    ```

    | Field | Type | Required | Description |
    | - | - | - | - |
    | `use_anthropic_endpoints` | boolean | No | Routes chat completions and responses requests through Anthropic-compatible endpoints. Default: `false`. |
  </Tab>
</Tabs>

***

## 1. Chat Completions

## Request Parameters

By default, DeepSeek Chat Completions use DeepSeek's OpenAI-compatible `/chat/completions` endpoint, authenticated with `Authorization: Bearer <key>`. For the full parameter reference and message conversion behavior, see [OpenAI Chat Completions](/providers/supported-providers/openai#1-chat-completions).

When `use_anthropic_endpoints` is enabled, requests are sent instead to DeepSeek's Anthropic-compatible endpoint (`/anthropic/v1/messages`), authenticated with `x-api-key: <key>`, and built using the shared Anthropic converters. For that parameter reference and message conversion behavior, see [Anthropic Chat Completions](/providers/supported-providers/anthropic#1-chat-completions).

## Authentication

| Mode | Header |
| - | - |
| Default (OpenAI-compatible) | `Authorization: Bearer <key>` |
| `use_anthropic_endpoints: true` | `x-api-key: <key>` |

Bifrost sets the correct header automatically based on the resolved endpoint mode for the request.

## Reasoning Parameter

* **Default (OpenAI-compatible):** Reasoning parameters follow the same conventions as the [OpenAI provider](/providers/supported-providers/openai#1-chat-completions) (for example, `reasoning.effort`).
* **`use_anthropic_endpoints: true`:** Reasoning/thinking parameters are mapped through the Anthropic converters (`reasoning` → `thinking`), the same as the [Anthropic provider](/providers/supported-providers/anthropic#1-chat-completions). Reasoning effort is sent as `output_config.effort` (Anthropic's own field placement), not nested under `thinking.reasoning_effort` as DeepSeek's native API documents it.

## Forced Tool Choice

DeepSeek models run with thinking enabled by default, even when no `reasoning` parameter is set, and reject certain forced `tool_choice` combinations while thinking is on. Bifrost automatically disables thinking (`thinking: {"type": "disabled"}`) to avoid this, but which combination triggers the fix depends on the endpoint mode:

* **Default (OpenAI-compatible):** Thinking is disabled when `tool_choice` is the generic `"required"` string (forcing some tool call, without pinning a specific one).
* **`use_anthropic_endpoints: true`:** Thinking is disabled when `tool_choice` pins a specific named function, for both Chat Completions and the Responses API. `tool_choice: "required"`/`"any"` is left untouched in this mode, since DeepSeek's Anthropic-compatible endpoint accepts that combination with thinking on.

## Extra Parameters

DeepSeek enables passthrough extra parameters for Chat Completions and Text Completions when using the default OpenAI-compatible endpoints. Extra parameters are **not** passed through by default when `use_anthropic_endpoints` is enabled.

***

## 2. Responses API

* **Default (OpenAI-compatible):** Responses requests fall back to Chat Completions, the same conversion pattern used by other OpenAI-compatible-only providers:

  ```
  ResponsesRequest → ChatRequest → Response conversion
  ```

* **`use_anthropic_endpoints: true`:** Responses requests are sent natively to DeepSeek's Anthropic-compatible endpoint at `/anthropic/v1/messages` — there is no internal conversion to Chat Completions. Both non-streaming and streaming Responses requests build an Anthropic-format request body directly from the `BifrostResponsesRequest` and convert the response back to Bifrost's Responses format.

Same parameter support as Chat Completions in either mode, with response format differences (output items instead of message content).

***
