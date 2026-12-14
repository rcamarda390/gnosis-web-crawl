---
title: "Client Configuration: Security & CORS (cont. 2)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/client.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Client Configuration: Security & CORS (cont. 2)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client-3.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client-5.md
---

# Client Configuration

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/client.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Client Configuration: Security & CORS (cont. 2).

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

The same lists apply to a caller's own headers on [relays](by-subject/bifrost/relays/bifrost-relays-configuration.md) (/relay/*). Baseline headers such as Content-Type, Accept and User-Agent are always forwarded there.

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
