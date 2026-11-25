---
title: "Schema Reference: server (cont. 2)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Schema Reference: server (cont. 2)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-13.md
---

# Schema Reference

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Schema Reference: server (cont. 2).

## server (cont. 2)

| Field | Type | Default | Description |
| - | - | - | - |
| a2a_grpc_port | integer | unset | Public port advertised for that gRPC listener. gRPC stays off while this or a2a_grpc_base_domain is unset. BIFROST_A2A_GRPC_LISTEN_PORT overrides the local bind port. |
| a2a_allow_private_push_callbacks | boolean | false | Allows Agent push delivery to loopback and private network addresses. For development and test environments only. |

base_path rules:

* It must start with /. A single trailing / is removed, and "" or "/" means the domain root.
* Segments may only use the characters A-Z a-z 0-9 - . _ ~, and may not be . or ... Surrounding whitespace is rejected, not trimmed.
* The first segment must not match a Bifrost route (such as api, v1, openai or health), a dashboard page root (workspace, login, oauth, agent, pprof) or a top-level dashboard file path (such as assets or images). Bifrost refuses to start otherwise.
* Passing -base-path / (or BIFROST_BASE_PATH=/) forces the domain root even when config.json sets a prefix.
* Requests are accepted with or without the prefix, so health checks and probes can stay on /health.
* Public URLs you set explicitly, such as client.bifrost_url, client.mcp_external_client_url, client.a2a_external_client_url, client.skills_external_client_url, client.oauth2_server_config.issuer_url and client.oauth2_server_config.browser_base_url, must include the prefix themselves.
* OAuth discovery for an issuer with a prefix lives at the host root (https://example.com/.well-known/oauth-authorization-server/bifrost, per RFC 8414), so the proxy must also forward /.well-known/ to Bifrost.

## proxy_config

The global outbound proxy from the dashboard's Proxy page. enable_for_scim *(enterprise)*, enable_for_inference and enable_for_api choose which components use it. Applied when new or changed under split mode, and on every startup under source_of_truth: "config.json".

```json theme={null}
{
  "proxy_config": {
    "enabled": true,
    "url": "http://proxy.example.com:8080",
    "enable_for_scim": true
  }
}
```

Full documentation: [Client → Global Proxy](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client.md).

## warp

The settings from the dashboard's Warp page: the models Warp runs on, its behaviour and limits, log search, and topics. It takes the same fields as PUT /api/warp/config and is validated the same way. Applied when new or changed under split mode, and on every startup under source_of_truth: "config.json". The warp feature flag under feature_flags is set separately.

```json theme={null}
{
  "warp": {
    "enabled": true,
    "provider": "anthropic",
    "model": "claude-sonnet-5-5",
    "embedding_provider": "openai",
    "embedding_model": "text-embedding-3-small",
    "embedding_dimension": 1536,
    "topic_discovery_min_requests": 100
  }
}
```

Full documentation: [Warp → Configure Warp](https://docs.getbifrost.ai/features/warp.md#configure-warp).

## Minimal Valid Config

```json theme={null}
{
  "$schema": "https://www.getbifrost.ai/schema",
  "encryption_key": "env.BIFROST_ENCRYPTION_KEY",
  "providers": {
    "openai": {
      "keys": [
        { "name": "primary", "value": "env.OPENAI_API_KEY", "models": ["*"], "weight": 1.0 }
      ]
    }
  },
  "config_store": { "enabled": false }
}
```
