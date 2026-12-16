---
title: "MCP: GET /api/mcp/clients: responses (cont. 11)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use MCP: GET /api/mcp/clients: responses (cont. 11)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-mcp.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-41.md
  - by-subject/bifrost-api/general/bifrost-api-mcp-43.md
---

# MCP

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#mcp · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use MCP: GET /api/mcp/clients: responses (cont. 11).

## GET /api/mcp/clients: responses (cont. 11)

  - last_failure: MCPConnectionFailure. The latest failure recorded by the instance serving the request for its own connection handling of this client: which step failed, the error it failed with, when that last happened, and when the current run of failures began. Present only after that instance has attempted a connect or check that failed. Absent while healthy, cleared the moment a check passes, and absent when a state changed without such an attempt, for example needs_reauth projected from a credential row that died before the next scheduled check ran. Describes only Bifrost's own connection checks and connect attempts, never the outcome of real tool calls made through the client.
    - stage: string, required. The step that failed: - connect: establishing the shared connection (dial, initialize, connect gate, or the initial list_tools a new connection must pass) - ping: the periodic check's ping over an existing sticky connection - list_tools: the periodic check's list_tools over an existing sticky connection - tool_discovery: the periodic check's ephemeral connect-discover-close cycle for per-call auth types - transport_lost: a live SSE connection dropped outside any check - credential: a credential the connection depends on was rejected upstream or rotated by an admin. One of: connect, ping, list_tools, tool_discovery, transport_lost, credential
    - message: string, required. The error the step failed with, whitespace-collapsed and capped at 512 characters.
    - at: string (date-time), required. The most recent failed attempt. While a client is unstable the check retries every 10 seconds, so this keeps moving for as long as the outage lasts.
    - since: string (date-time), required. The first failed attempt of the current unhealthy run.

## GET /api/mcp/clients: responses (cont. 12)

  - node_states: object, map of string to MCPInstanceState. Per-instance breakdown behind state in a distributed deployment: instance ID -> that instance's own self-reported state and last_failure. Present when instances disagree (state is then degraded) and when they all agree on unstable, so each instance's own reason is visible. Never present in a single-instance deployment.
    - state: string, required. That instance's own self-reported connection state. Never degraded, which only ever exists as the aggregate above this map.. One of: healthy, unstable, error, pending_verification, needs_reauth, disabled
    - last_failure: MCPConnectionFailure. The latest failure recorded by the instance serving the request for its own connection handling of this client: which step failed, the error it failed with, when that last happened, and when the current run of failures began. Present only after that instance has attempted a connect or check that failed. Absent while healthy, cleared the moment a check passes, and absent when a state changed without such an attempt, for example needs_reauth projected from a credential row that died before the next scheduled check ran. Describes only Bifrost's own connection checks and connect attempts, never the outcome of real tool calls made through the client.
      - (fields of MCPConnectionFailure listed above)
  - vk_configs: array of object. Virtual key assignments for this MCP client
    - virtual_key_id: string. ID of the virtual key
    - virtual_key_name: string. Display name of the virtual key
    - tools_to_execute: array of string. Tools this virtual key is allowed to call on this MCP client. ["*"] => all tools allowed ["tool1", "tool2"] => only the specified tools
