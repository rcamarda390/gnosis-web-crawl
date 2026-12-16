---
title: "Configuration: PUT /api/config: request body (cont. 8)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#configuration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Configuration: PUT /api/config: request body (cont. 8)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-configuration.md
  - by-subject/bifrost-api/general/bifrost-api-configuration-12.md
  - by-subject/bifrost-api/general/bifrost-api-configuration-14.md
---

# Configuration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#configuration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Configuration: PUT /api/config: request body (cont. 8).

## PUT /api/config: request body (cont. 8)

    - max_steps: integer. Maximum interpreter computation steps per execution. 0 uses the default of 1000000.
    - max_memory_bytes: integer. Estimated allocation budget per execution in bytes. 0 uses the default of 67108864.
    - max_log_bytes: integer. Maximum log output per execution in bytes, including newlines. 0 uses the default of 65536.
    - max_tool_calls: integer. Maximum nested MCP tool calls per execution. 0 uses the default of 64.
    - max_value_bytes: one of: integer, any. Size budget for each tool payload and converted result in bytes. Must be 0 (default of 1048576) or at least 1024.
    - max_nesting_depth: integer. Maximum nesting depth of values crossing the tool boundary. 0 uses the default of 64.
  - required_headers: array of string. Headers that must be present on every request. Requests missing any of these headers are rejected with 400. Case-insensitive matching.
  - logging_headers: array of string. Headers to capture in log metadata. Values are extracted from incoming requests and stored in the metadata field of log entries. Case-insensitive matching. No restart required.
  - retain_content_in_object_storage: boolean. When content logging is disabled (by config or per-request header), still offload request/response content to object storage as hidden instead of dropping it.. Default: false
  - allow_direct_keys: boolean. Allow callers to bypass the registered key pool by sending the x-bf-direct-key header.. Default: false
  - disable_db_pings_in_health: boolean. Skip database pings in the /health check.. Default: false
  - dump_errors_in_console_logs: boolean. Dump error details in console logs.. Default: false

## PUT /api/config: request body (cont. 9)

  - dual_credential_conflict_behavior: string. Behavior when an inference request carries both an identity-provider token and a virtual key. Omit or send an empty string to keep the stored value (default prefer_idp). 'error' is refused with 400 while any MCP client uses auth_type token_exchange.. One of: , prefer_idp, prefer_vk, error
  - allowed_headers: array of string. Additional allowed headers for CORS and WebSocket. Changing it requires a restart.
  - mcp_disable_auto_tool_inject: boolean. When true, MCP tools are not injected into requests by default.. Default: false
  - mcp_enable_temp_token_auth: boolean. When true, scoped temporary tokens can authorize the MCP per-user OAuth and per-user-headers auth pages.. Default: false
  - async_job_result_ttl: integer. Default TTL for async job results in seconds (default 3600). 0 or omitted keeps the stored value.
  - whitelisted_routes: array of string. Routes that bypass the auth middleware. Applied without a restart.
  - hide_deleted_virtual_keys_in_filters: boolean. Hide deleted virtual keys from logs and MCP logs filter data.. Default: false
  - enforce_vk_object_ownership: boolean. Restrict provider objects (files, batches, containers, ...) to the virtual key that created them. Applied only when the field is sent; omit it to keep the stored value.. Default: true
  - hidden_request_types: array of string. Request types excluded from dashboard and log API reads. Logs are still written.
  - routing_chain_max_depth: integer. Maximum depth for routing rule chain evaluation (default 10). 0 or omitted keeps the stored value.
  - a2a_store_raw_request_response: boolean. Store raw Agent Gateway requests and responses. Applied only when the field is sent.. Default: false
