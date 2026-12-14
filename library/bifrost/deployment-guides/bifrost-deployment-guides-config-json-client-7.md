---
title: "Client Configuration: Authentication"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/client.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Client Configuration: Authentication."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client-6.md
---

# Client Configuration

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/client.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Client Configuration: Authentication.

## Authentication

governance.auth_config protects the Bifrost dashboard and management API with username/password auth.

| Field | Type | Default | Description |
| - | - | - | - |
| is_enabled | boolean | false | Enable username/password auth |
| admin_username | string | - | Admin username |
| admin_password | string | - | Admin password (use env. reference) |
| disable_auth_on_inference | boolean | false | Skip auth check on /v1/* inference routes |

```json theme={null}
{
  "governance": {
    "auth_config": {
      "is_enabled": true,
      "admin_username": "env.BIFROST_ADMIN_USERNAME",
      "admin_password": "env.BIFROST_ADMIN_PASSWORD",
      "disable_auth_on_inference": false
    }
  }
}
```

> [!NOTE]
>
> A top-level auth_config is also accepted for backwards compatibility, but governance.auth_config is the preferred location.

## Encryption Key

```json theme={null}
{
  "encryption_key": "env.BIFROST_ENCRYPTION_KEY"
}
```

| Notes |
| - |
| Accepts any string; Bifrost derives a 32-byte AES-256 key using Argon2id |
| Can also be set via the BIFROST_ENCRYPTION_KEY environment variable |
| Once set and the database is populated, the key cannot be changed without clearing the database |
| Omitting the key stores data in plain text - not recommended for production |

## Global Proxy

The global outbound proxy is the one on the dashboard's Config → Proxy page, including which components send their outbound requests through it. Declare it as a top-level proxy_config (not to be confused with a provider's own [proxy_config](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers.md)):

```json theme={null}
{
  "proxy_config": {
    "enabled": true,
    "type": "http",
    "url": "http://proxy.example.com:8080",
    "username": "env.PROXY_USERNAME",
    "password": "env.PROXY_PASSWORD",
    "no_proxy": "localhost,.internal.example.com",
    "timeout": 30,
    "enable_for_scim": true,
    "enable_for_inference": false,
    "enable_for_api": false
  }
}
```

| Field | Default | Description |
| - | - | - |
| enabled | false | Turn the proxy on |
| type | "http" | Proxy type. Only http is supported |
| url | - | Proxy URL. Required when enabled is true. Supports env.VAR_NAME |
| username / password | - | Optional proxy credentials. Support env.VAR_NAME |
| no_proxy | - | Comma-separated hosts that bypass the proxy: exact hosts, .example.com (domain and subdomains), *.example.com (subdomains only), or * |
| timeout | 0 | Connection timeout in seconds |
| skip_tls_verify | false | Skip TLS verification for the proxy |
| enable_for_scim | false | *(enterprise)* Route SCIM directory sync and identity-provider requests through the proxy |
| enable_for_inference | false | Route inference requests through the proxy |
| enable_for_api | false | Route API requests through the proxy |

## Full Example

```json theme={null}
{
  "$schema": "https://www.getbifrost.ai/schema",
  "encryption_key": "env.BIFROST_ENCRYPTION_KEY",

  "governance": {
    "auth_config": {
      "is_enabled": true,
      "admin_username": "env.BIFROST_ADMIN_USERNAME",
      "admin_password": "env.BIFROST_ADMIN_PASSWORD",
      "disable_auth_on_inference": false
    }
  },

  "client": {
    "initial_pool_size": 1000,
    "drop_excess_requests": true,

    "enable_logging": true,
    "disable_content_logging": false,
    "log_retention_days": 90,
    "logging_headers": ["x-request-id", "x-user-id"],

    "mcp_external_client_url": "env.BIFROST_EXTERNAL_URL",

    "allowed_origins": ["https://app.yourcompany.com"],
    "enforce_auth_on_inference": true,
    "max_request_body_size_mb": 100,

    "header_filter_config": {
      "allowlist": [],
      "denylist": []
    },
    "required_headers": [],

    "compat": {
      "should_drop_params": false
    },

    "prometheus_labels": ["environment=production"],

    "mcp_agent_depth": 10,
    "mcp_tool_execution_timeout": 30,

    "async_job_result_ttl": 3600
  }
}
```
