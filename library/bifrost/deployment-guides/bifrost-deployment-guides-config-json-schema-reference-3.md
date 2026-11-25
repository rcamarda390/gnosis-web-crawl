---
title: "Schema Reference: source_of_truth"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Schema Reference: source_of_truth."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-2.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-schema-reference-4.md
---

# Schema Reference

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Schema Reference: source_of_truth.

## source_of_truth

Controls how config.json is reconciled with the config store at startup.

| Value | Behaviour |
| - | - |
| "split" *(default)* | File-backed rows seed or update the config store by hash, while unchanged file-backed rows preserve UI/API edits |
| "config.json" | Explicitly present file sections are authoritative and replace matching DB state on startup |

Missing and empty sections behave differently when source_of_truth is "config.json". A missing section leaves DB rows untouched; a present empty section is authoritative and can prune matching DB rows.

```json theme={null}
{
  "source_of_truth": "config.json",
  "plugins": []
}
```

The example above makes the plugins section present and empty, so stored plugins are removed on startup. See [Source of Truth & Reconciliation](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-source-of-truth.md) for section-by-section behavior.

## client

Controls the worker pool, logging pipeline, security, and SDK shims. All fields are optional.

## client (cont. 1)

| Field | Type | Default | Description |
| - | - | - | - |
| initial_pool_size | integer | 300 | Pre-allocated goroutines per provider queue |
| drop_excess_requests | boolean | false | Return HTTP 429 when queue is full |
| enable_logging | boolean | true\* | Persist request/response logs (* auto-enabled when logs_store is set) |
| disable_content_logging | boolean | false | Strip message content from logs |
| log_retention_days | integer | 365 | Days to retain log entries |
| logging_headers | array | [] | HTTP headers to capture in log metadata |
| hidden_request_types | array | [] | Request types hidden from Logs and Dashboard reads; logs are still stored |
| enforce_auth_on_inference | boolean | false | Require a virtual key on every /v1/* request |
| allowed_origins | array | ["*"] | CORS allowed origins |
| allow_direct_keys | boolean | false | Let callers bypass the key pool with x-bf-direct-key: true + a raw provider key |
| delete_expired_virtual_keys | boolean | false | Daily cleanup job deletes expired virtual keys; a key's delete_after_expire overrides it |
| max_request_body_size_mb | integer | 100 | Maximum request body in MB |
| whitelisted_routes | array | [] | Routes that bypass auth middleware |
| allowed_headers | array | [] | Additional headers permitted for CORS/WebSocket |
| required_headers | array | [] | Headers that must be present on every request |
| header_filter_config | object | - | allowlist / denylist for x-bf-eh-* forwarded headers |
| prometheus_labels | array | [] | Custom labels for all Prometheus metrics |
| compat | object | - | SDK compatibility shims (should_drop_params, convert_text_to_chat, etc.) |
| mcp_agent_depth | integer | 10 | Max tool-call recursion depth |
| mcp_tool_execution_timeout | integer or string | 30 | Per-tool execution timeout in seconds (integer = seconds, string = Go duration like "30s", "2m") |
| mcp_tool_sync_interval | integer | 10 | Tool sync interval in minutes (0 = default of 10 minutes) |
