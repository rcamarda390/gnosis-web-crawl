---
title: "Client Configuration: Security & CORS (cont. 2)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/client.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Client Configuration: Security & CORS (cont. 2)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client-3.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client-5.md
---

# Client Configuration

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/client.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Client Configuration: Security & CORS (cont. 2).

## Security & CORS (cont. 2)

> [!NOTE]
>
> While dashboard auth is disabled or unconfigured, or Bifrost runs without a config store (config_store.enabled: false), a request to the management API (/api/*, /ws, /metrics) that carries an Origin header is accepted only from a localhost origin, from the gateway's own origin (the Origin host and port match the request's Host, as for the bundled dashboard's own requests such as PUT /api/config), or from an origin listed in allowed_origins by name or pattern (for example https://*.example.com); the "*" entry does not count, and other origins receive 403. Requests without an Origin header (CLI and SDKs), whitelisted routes such as /health, and inference routes are unaffected. If the dashboard sits behind a proxy that rewrites the Host header, list its public origin in allowed_origins. To call the management API from a web app on another origin, list that origin explicitly, or enable dashboard authentication, which lifts this check. Dashboard authentication needs the config store: with config_store.enabled: false it cannot be turned on, so listing the origin is the only option.
>
> The MCP gateway (/mcp) applies the same rule to browser requests while enforce_auth_on_inference is off: only localhost origins and origins listed in allowed_origins by name or pattern reach it, and other origins receive 403. Requests from the gateway's own origin are not exempt there, since a page that took over the gateway's address would also look same-origin. With inference auth on, allowed_origins applies as configured, including "*". To reach the MCP gateway from a web app on another origin, list that origin explicitly, or turn on enforce_auth_on_inference.

## Header Filtering

Controls which x-bf-eh-* extra headers are forwarded to upstream LLM providers.

| Field | Type | Default | Description |
| - | - | - | - |
| header_filter_config.allowlist | array of strings | [] | Only these headers are forwarded (whitelist mode) |
| header_filter_config.denylist | array of strings | [] | These headers are always blocked |
| required_headers | array of strings | [] | Headers that must be present on every request (rejected with 400 if missing) |

When both allowlist and denylist are empty, all x-bf-eh-* headers pass through. Specifying an allowlist enables strict whitelist mode - only listed headers are forwarded.

```json theme={null}
{
  "client": {
    "header_filter_config": {
      "allowlist": [
        "x-bf-eh-anthropic-version",
        "x-bf-eh-openai-beta"
      ],
      "denylist": []
    },
    "required_headers": ["x-request-id"]
  }
}
```

## Compat Shims

Compatibility flags that let Bifrost silently adapt request/response shapes for SDK integrations.

| Field | Type | Default | Description |
| - | - | - | - |
| compat.convert_text_to_chat | boolean | false | Wrap legacy /v1/completions text requests as chat messages |
| compat.convert_chat_to_responses | boolean | false | Translate chat completions to Responses API format |
| compat.should_drop_params | boolean | false | Silently drop unsupported parameters instead of erroring |
| compat.should_convert_params | boolean | false | Auto-convert parameter values across provider schemas |
| compat.azure_deepseek | boolean | false | Convert Azure DeepSeek responses requests to chat completions so reasoning is preserved for coding harnesses |
| compat.force_reasoning_only_models_to_responses | boolean | true | Convert chat completion requests to Responses for models whose datasheet sets supports_reasoning_with_tool_calls: false, so reasoning is kept instead of forced off |
| compat.convert_decision_to_responses | boolean | false | Answer decision requests for models without a native decisions endpoint through the Responses API. See [Decision-to-Responses Emulation](https://docs.getbifrost.ai/features/compat-plugin.md#4-decision-to-responses-emulation) |

```json theme={null}
{
  "client": {
    "compat": {
      "should_drop_params": true,
      "convert_text_to_chat": true
    }
  }
}
```
