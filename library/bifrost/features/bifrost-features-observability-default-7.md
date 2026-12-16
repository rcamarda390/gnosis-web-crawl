---
title: "Built-in Observability: How It Works"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/default.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Built-in Observability: How It Works."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-default.md
  - by-subject/bifrost/features/bifrost-features-observability-default-6.md
  - by-subject/bifrost/features/bifrost-features-observability-default-8.md
---

# Built-in Observability

> Source: https://docs.getbifrost.ai/features/observability/default.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Built-in Observability: How It Works.

## How It Works

There are two ways headers get captured into log metadata:

1. Configured Logging Headers - Define a list of header names in the configuration. The logging plugin looks up each configured header (case-insensitive) and stores its value in the metadata.

2. x-bf-lh-* Prefix (Automatic) - Any request header with the x-bf-lh- prefix is automatically captured into metadata with no configuration needed. The prefix is stripped and the remainder becomes the metadata key.

| Request Header | Metadata Key | Metadata Value |
| - | - | - |
| x-bf-lh-tenant-id: acme | tenant-id | acme |
| x-bf-lh-env: production | env | production |
| x-bf-lh-region: us-east-1 | region | us-east-1 |

Both methods can be used together - configured headers and x-bf-lh-* headers are merged into the same metadata map.

Requests made with a virtual key that has [metadata](by-subject/bifrost/features/bifrost-features-governance-virtual-keys.md) also get the key's metadata in the same map. The key's values are applied last, so on a key collision they override header values.

## Configuring Logging Headers

> [tab] Web UI
>
> 1. Navigate to Config > Logging
>
> 2. Ensure Enable Logs is toggled on
>
> 3. Scroll to Logging Headers
>
>    Logging Headers Configuration
>
> 4. Enter a comma-separated list of header names (e.g., X-Tenant-ID, X-Correlation-ID)
>
> 5. Click Save Changes
>
> Changes take effect immediately - no restart required.

> [tab] API
>
> Include logging_headers in the client_config when updating the configuration:
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/config \
>   -H "Content-Type: application/json" \
>   -d '{
>     "client_config": {
>       "logging_headers": ["X-Tenant-ID", "X-Correlation-ID"]
>     }
>   }'
> ```

> [tab] config.json
>
> Add logging_headers to the client section:
>
> ```json theme={null}
> {
>   "client": {
>     "enable_logging": true,
>     "logging_headers": ["X-Tenant-ID", "X-Correlation-ID"]
>   }
> }
> ```
>
> | Field | Type | Required | Description |
> | - | - | - | - |
> | logging_headers | string[] | No | List of header names to capture in log metadata. Case-insensitive. No restart required. |

## Usage Examples

Configured headers:

```bash theme={null}
# Config has: logging_headers: ["X-Tenant-ID", "X-Correlation-ID"]
curl http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "X-Tenant-ID: tenant-123" \
  -H "X-Correlation-ID: req-abc-456" \
  -d '{"model": "gpt-4o", "messages": [{"role": "user", "content": "Hello"}]}'
```

Log metadata: {"x-tenant-id": "tenant-123", "x-correlation-id": "req-abc-456"}

Ad-hoc x-bf-lh-* headers (no config needed):

```bash theme={null}
curl http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "x-bf-lh-env: production" \
  -H "x-bf-lh-version: v2.1.0" \
  -d '{"model": "gpt-4o", "messages": [{"role": "user", "content": "Hello"}]}'
```

Log metadata: {"env": "production", "version": "v2.1.0"}

## Viewing Metadata in the UI

Metadata is displayed in the log detail view for both LLM and MCP logs as individual key-value entries alongside other request details.

Log Entry with Metadata

## Combining with Required Headers

[Required headers](by-subject/bifrost/features/bifrost-features-governance-required-headers.md) and logging headers serve different purposes and can be used together:

| Feature | Purpose | Effect on Request |
| - | - | - |
| Required Headers | Enforce header presence | Rejects request if missing (400) |
| Logging Headers | Capture header values | No effect on request - only logs metadata |

A common pattern is to require a header and log it:

```json theme={null}
{
  "client": {
    "required_headers": ["X-Tenant-ID"],
    "logging_headers": ["X-Tenant-ID"]
  }
}
```
