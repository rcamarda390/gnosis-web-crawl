---
title: "Client Configuration: Compat Shims"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/client.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Client Configuration: Compat Shims."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client-4.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client-6.md
---

# Client Configuration

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/client.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Client Configuration: Compat Shims.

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
| compat.convert_decision_to_responses | boolean | false | Answer decision requests for models without a native decisions endpoint through the Responses API. See [Decision-to-Responses Emulation](by-subject/bifrost/features/bifrost-features-compat-plugin.md) |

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

## Agent Gateway and Skills Marketplace URLs

Configure these public base URLs independently. Neither feature derives its public URL from request headers.

Public base URLs for MCP, Agent Gateway, and Skills must use HTTP or HTTPS and must not contain userinfo, query strings, or fragments. Ports and path prefixes are supported. When Bifrost is served under a path prefix ([server.base_path](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference.md)), include the prefix in these URLs: Bifrost does not add it to URLs you set explicitly. API updates reject invalid URLs without echoing their values. Config loading ignores invalid overrides: Agent Gateway and skills marketplace serving stay disabled, while MCP retains its request-derived callback fallback.

| Field | Type | Default | Description |
| - | - | - | - |
| a2a_external_client_url | string or secret reference | Unset | Enables Agent Gateway protocol operations and supplies agent-card and push-callback URLs. |
| skills_external_client_url | string or secret reference | Unset | Enables Skills Repository marketplace registration and serving. Git must also be installed on the server. |

```json theme={null}
{
  "client": {
    "a2a_external_client_url": "https://bifrost.example.com",
    "skills_external_client_url": "https://bifrost.example.com"
  }
}
```

Both fields support environment references such as env.BIFROST_EXTERNAL_URL and vault references. They may share a value, but there is no common base-URL setting.

Without a resolved Agent Gateway URL, HTTP protocol endpoints return 503 and A2A gRPC operations return UNAVAILABLE. Agent registration and management remain available. Without a resolved skills URL, marketplace registration and serving are disabled; skill management and direct downloads remain available.

## Agent Gateway and Skills Marketplace URLs (cont. 1)

Use Agents → Agent Settings or Skills → Skills Settings to update the corresponding URL in the dashboard. See [Agent Gateway configuration](by-subject/bifrost/features/bifrost-features-agent-gateway-configuration.md) and [Skills Repository marketplace access](by-subject/bifrost/features/bifrost-features-skills-repository.md).
