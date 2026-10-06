---
title: "Built-in Observability: Configuring Logging Headers"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/default.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Built-in Observability: Configuring Logging Headers."
relates_to: ["bifrost-features-observability-default", "bifrost-features-observability-default-5", "bifrost-features-observability-default-7"]
---

# Built-in Observability

> Source: https://docs.getbifrost.ai/features/observability/default.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Built-in Observability: Configuring Logging Headers.

## Configuring Logging Headers

<Tabs group="logging-headers-config">
  <Tab title="Web UI">
    1. Navigate to **Config** > **Logging**

    2. Ensure **Enable Logs** is toggled on

    3. Scroll to **Logging Headers**

           <img src="https://mintcdn.com/bifrost/CVvwrvkfbZwQQypx/media/ui-logging-headers-setting.png?fit=max&auto=format&n=CVvwrvkfbZwQQypx&q=85&s=a0caa5198269540c298174fde63ebda1" alt="Logging Headers Configuration" width="3492" height="2262" data-path="media/ui-logging-headers-setting.png" />

    4. Enter a comma-separated list of header names (e.g., `X-Tenant-ID, X-Correlation-ID`)

    5. Click **Save Changes**

    Changes take effect immediately - no restart required.
  </Tab>

  <Tab title="API">
    Include `logging_headers` in the `client_config` when updating the configuration:

    ```bash theme={null}
    curl -X PUT http://localhost:8080/api/config \
      -H "Content-Type: application/json" \
      -d '{
        "client_config": {
          "logging_headers": ["X-Tenant-ID", "X-Correlation-ID"]
        }
      }'
    ```
  </Tab>

  <Tab title="config.json">
    Add `logging_headers` to the `client` section:

    ```json theme={null}
    {
      "client": {
        "enable_logging": true,
        "logging_headers": ["X-Tenant-ID", "X-Correlation-ID"]
      }
    }
    ```

    | Field | Type | Required | Description |
    | - | - | - | - |
    | `logging_headers` | `string[]` | No | List of header names to capture in log metadata. Case-insensitive. No restart required. |
  </Tab>
</Tabs>

## Usage Examples

**Configured headers:**

```bash theme={null}
# Config has: logging_headers: ["X-Tenant-ID", "X-Correlation-ID"]
curl http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "X-Tenant-ID: tenant-123" \
  -H "X-Correlation-ID: req-abc-456" \
  -d '{"model": "gpt-4o", "messages": [{"role": "user", "content": "Hello"}]}'
```

Log metadata: `{"x-tenant-id": "tenant-123", "x-correlation-id": "req-abc-456"}`

**Ad-hoc `x-bf-lh-*` headers (no config needed):**

```bash theme={null}
curl http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "x-bf-lh-env: production" \
  -H "x-bf-lh-version: v2.1.0" \
  -d '{"model": "gpt-4o", "messages": [{"role": "user", "content": "Hello"}]}'
```

Log metadata: `{"env": "production", "version": "v2.1.0"}`

## Viewing Metadata in the UI

Metadata is displayed in the log detail view for both LLM and MCP logs as individual key-value entries alongside other request details.

<img src="https://mintcdn.com/bifrost/CVvwrvkfbZwQQypx/media/ui-log-metadata-display.png?fit=max&auto=format&n=CVvwrvkfbZwQQypx&q=85&s=48af40219931aafd188af50a6ccc4443" alt="Log Entry with Metadata" width="3492" height="2258" data-path="media/ui-log-metadata-display.png" />

## Combining with Required Headers

[Required headers](../governance/required-headers) and logging headers serve different purposes and can be used together:

| Feature | Purpose | Effect on Request |
| - | - | - |
| **Required Headers** | Enforce header presence | Rejects request if missing (400) |
| **Logging Headers** | Capture header values | No effect on request - only logs metadata |

A common pattern is to require a header **and** log it:

```json theme={null}
{
  "client": {
    "required_headers": ["X-Tenant-ID"],
    "logging_headers": ["X-Tenant-ID"]
  }
}
```

***
