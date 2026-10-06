---
title: "Required Headers"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/governance/required-headers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Required Headers."
relates_to: ["bifrost-features-governance-required-headers-2"]
---

# Required Headers

> Source: https://docs.getbifrost.ai/features/governance/required-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Required Headers.

> Enforce mandatory headers on every request through governance.

## Overview

Required headers let you enforce that specific HTTP headers are present on every LLM and MCP request passing through Bifrost. If a request is missing any required header, the governance plugin rejects it with a **400 Bad Request** error before it reaches the provider.

This is useful for:

* **Tenant isolation** - Require `X-Tenant-ID` to identify the calling tenant
* **Audit trails** - Require `X-Correlation-ID` for request tracing across services
* **Custom routing metadata** - Require headers your infrastructure depends on

<Note>
  Required headers validation requires **governance to be enabled**. The check runs in both `PreLLMHook` and `PreMCPHook`, so it applies to all inference and MCP tool execution requests.
</Note>

Header matching is **case-insensitive** - configuring `X-Tenant-ID` will match `x-tenant-id`, `X-TENANT-ID`, or any other casing.

***

## How it works

```mermaid theme={null}
graph LR
    A[Request] --> B{All required<br/>headers present?}
    B -->|Yes| C[Continue to<br/>governance evaluation]
    B -->|No| D[400 Bad Request<br/>missing_required_headers]
```

When a request arrives:

1. The HTTP transport middleware stores all request headers in the Bifrost context (lowercased keys)
2. The governance plugin's `PreLLMHook` / `PreMCPHook` checks for each required header
3. If any are missing, the request is rejected immediately with a `400` status and a JSON error listing the missing headers

**Example error response:**

```json theme={null}
{
  "error": {
    "message": "missing required headers: x-tenant-id, x-correlation-id",
    "type": "missing_required_headers"
  }
}
```

***

## Configuration

<Tabs group="config-method">
  <Tab title="Web UI">
    1. Navigate to **Config** > **Security Settings**

    2. Ensure **Governance** is enabled (the required headers section only appears when governance is active)

    3. Scroll to **Required Headers**

           <img src="https://mintcdn.com/bifrost/Y7nEQ24nGCnshFZN/media/ui-required-headers-setting.png?fit=max&auto=format&n=Y7nEQ24nGCnshFZN&q=85&s=a69ef04ef91110b3862e118cbc753ea6" alt="Required Headers Configuration" width="3492" height="2262" data-path="media/ui-required-headers-setting.png" />

    4. Enter a comma-separated list of header names (e.g., `X-Tenant-ID, X-Correlation-ID`)

    5. Click **Save Changes**

    Changes take effect immediately - no restart required.
  </Tab>

  <Tab title="API">
    Include `required_headers` in the `client_config` when updating the configuration:

    ```bash theme={null}
    curl -X PUT http://localhost:8080/api/config \
      -H "Content-Type: application/json" \
      -d '{
        "client_config": {
          "required_headers": ["X-Tenant-ID", "X-Correlation-ID"]
        }
      }'
    ```

    To clear required headers, pass an empty array:

    ```bash theme={null}
    curl -X PUT http://localhost:8080/api/config \
      -H "Content-Type: application/json" \
      -d '{
        "client_config": {
          "required_headers": []
        }
      }'
    ```
  </Tab>

  <Tab title="config.json">
    Add `required_headers` to the `client` section:

    ```json theme={null}
    {
      "client": {
        "required_headers": ["X-Tenant-ID", "X-Correlation-ID"]
      }
    }
    ```

    | Field | Type | Required | Description |
    | - | - | - | - |
    | `required_headers` | `string[]` | No | List of header names that must be present on every request. Case-insensitive. |
  </Tab>
</Tabs>

***
