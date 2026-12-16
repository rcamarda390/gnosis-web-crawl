---
title: "Configuration: PUT /api/config: request body (cont. 4)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#configuration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Configuration: PUT /api/config: request body (cont. 4)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-configuration.md
  - by-subject/bifrost-api/general/bifrost-api-configuration-10.md
  - by-subject/bifrost-api/general/bifrost-api-configuration-12.md
---

# Configuration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#configuration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Configuration: PUT /api/config: request body (cont. 4).

## PUT /api/config: request body (cont. 4)

  - vk_rotation_cooldown: string or integer. Cooldown after virtual key rotation - grace period during which the previous key value still authenticates. Writes accept a Go duration string (e.g. "5m", "1h"); integer values and API responses are nanoseconds (Go duration encoding). 0 or an empty string disables the grace period, revoking the previous value immediately on the next rotation. Maximum 30 days.. Default: 0
  - enforce_governance_header: boolean. Deprecated: use enforce_auth_on_inference instead. Deprecated
  - max_request_body_size_mb: integer. Maximum request body size in MB
  - compat: object. Compat plugin configuration
    - convert_text_to_chat: boolean. Convert text completion requests to chat
    - convert_chat_to_responses: boolean. Convert chat completion requests to responses
    - should_drop_params: boolean. Drop unsupported parameters based on model catalog
    - should_convert_params: boolean. Converts model parameter values that are not supported by the model. Default: false
    - azure_deepseek: boolean. Convert Azure DeepSeek responses requests to chat completions so reasoning is preserved for coding harnesses. Default: false
    - force_reasoning_only_models_to_responses: boolean. Convert chat completion requests to responses for models whose datasheet sets supports_reasoning_with_tool_calls to false, so reasoning is kept instead of being forced off. Default: true
    - convert_decision_to_responses: boolean. Emulate decision requests through the model's Responses API (a forced function tool) when the provider does not serve the model on a native decisions endpoint. Off by default: without it, such requests fail with unsupported_operation. Default: false
  - log_retention_days: integer. Number of days to retain logs

## PUT /api/config: request body (cont. 5)

  - delete_expired_virtual_keys: boolean. Delete expired virtual keys automatically. A daily cleanup job removes every key whose expiry has passed unless the key sets delete_after_expire to false; keys with delete_after_expire true are removed regardless.. Default: false
  - header_filter_config: object. Header filter configuration
    - allowlist: array of string
    - denylist: array of string
  - mcp_agent_depth: integer. Depth of MCP agent
  - mcp_tool_execution_timeout: integer. Timeout for MCP tool execution in seconds
  - mcp_tool_sync_interval: integer. Global tool-list sync interval in minutes for MCP clients. Applies to clients whose per-client tool_sync_interval is 0 or omitted; a per-client positive value overrides it. When 0 or unset, a 10-minute default applies.
  - mcp_max_protocol_version: string. Newest MCP protocol version Bifrost offers MCP servers; a server can still negotiate an older one. "auto" uses the newest version Bifrost supports. Applies to servers whose own max_protocol_version is "". An empty value (nothing stored) behaves as "auto". On update, omitting it or sending "" keeps the stored value. Deployments upgraded with existing MCP servers start at "2025-06-18"; fresh installs start on "auto". A change reconnects affected servers at the new version.. One of: , auto, 2026-07-28, 2025-11-25, 2025-06-18
  - mcp_server_max_protocol_version: string. Newest MCP protocol version Bifrost's own MCP endpoint (/mcp) serves to clients. "auto", or an empty value, serves every version Bifrost supports. Below "2025-11-25", sign-in with Client ID Metadata Documents is turned off and clients register dynamically instead; sign-ins already granted keep working. On update, omitting it or sending "" keeps the stored value. Applies without a restart.. One of: , auto, 2026-07-28, 2025-11-25, 2025-06-18
  - mcp_code_mode_binding_level: string. Binding level for MCP code mode
