---
title: "Client Configuration"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/client.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Client Configuration."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-client-2.md
---

# Client Configuration

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/client.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Client Configuration.

> Configure the Bifrost client in config.json - connection pool, logging, CORS, header filtering, compat shims, and MCP settings

The client block controls how Bifrost manages its internal worker pool, request logging, authentication enforcement, header policies, SDK compatibility shims, and MCP agent behaviour.

## Connection Pool

| Field | Type | Default | Description |
| - | - | - | - |
| initial_pool_size | integer | 300 | Pre-allocated worker goroutines per provider queue |
| drop_excess_requests | boolean | false | Drop requests when queue is full instead of waiting (returns HTTP 429) |

A larger pool reduces latency spikes under burst load at the cost of higher baseline memory. 500–1000 is a common starting point for production workloads with multiple providers.

```json theme={null}
{
  "client": {
    "initial_pool_size": 1000,
    "drop_excess_requests": true
  }
}
```

## Request & Response Logging

| Field | Type | Default | Description |
| - | - | - | - |
| enable_logging | boolean | - | Log all LLM requests and responses |
| disable_content_logging | boolean | false | Strip message content from the Bifrost log store (keeps metadata only) |
| retain_content_in_object_storage | boolean | false | When content logging is disabled, offload the full content to object storage as hidden instead of dropping it. Never served back through the UI or API. Requires object storage on the logs store. See [Content Logging](by-subject/bifrost/features/bifrost-features-observability-content-logging.md) |
| object_storage_tags | object | - | Tags written on log objects in object storage, per log table. A table left out keeps its default tags. Also editable in the UI under Logs Settings. See [Object tags](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-storage.md) |
| allow_per_request_content_storage_override | boolean | false | Allow individual requests to override content storage via the x-bf-disable-content-logging header or its context key, and to opt in to raw-byte persistence via x-bf-store-raw-request-response. When false, the global disable_content_logging setting is authoritative and per-request overrides are ignored. See [Request Options](by-subject/bifrost/providers/bifrost-providers-request-options.md) |
| log_retention_days | integer | 365 | Days to retain log entries in the store |
| logging_headers | array of strings | [] | HTTP request headers to capture in log metadata |
| hidden_request_types | array of strings | [] | Request types hidden from Logs and Dashboard reads. Logs are still stored. Also editable in the UI under Logs Settings. See [Hiding request types from the dashboard](by-subject/bifrost/architecture/bifrost-architecture-framework-log-store.md) |
