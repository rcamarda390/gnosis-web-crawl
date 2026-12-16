---
title: "v2.3.0: ✨ Features (cont. 17)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: ✨ Features (cont. 17)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-9.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-11.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: ✨ Features (cont. 17).

## ✨ Features (cont. 17)

* MCP Connection Recovery and Tool Refresh - POST /api/mcp/client/{id}/refresh-tools (and a Refresh tools action in the client table) re-discovers a client's tools immediately, for every client type including per-user and per-call clients. Tool calls that fail because the server dropped its session ("session terminated", "session not found", "need to re-initialize") trigger an immediate reconnect and, where safe, a retry; a failed live-connection check now triggers the documented reconnect, and a failed make-before-break re-dial keeps the live connection. Health probes retry timeouts but treat dead sessions and auth rejections as permanent. POST /api/mcp/client/{id}/reregister (dashboard: "Reauthorize with a new client") registers a new dynamic OAuth client and runs consent against it when the upstream forgot the old client_id
* Code Mode Execution Limits - Code mode now runs in-process on a pinned Starlark runtime with per-execution budgets instead of child processes. New mcp.tool_manager_config.code_mode_limits (also client.mcp_code_mode_limits through the config API, the MCP settings page and Helm) sets max_source_bytes (default 64 KiB), max_steps (1,000,000), max_memory_bytes (64 MiB), max_log_bytes (64 KiB), max_tool_calls (64), max_value_bytes (1 MiB, minimum 1024) and max_nesting_depth (64, maximum 1000). Cyclic or oversized results are rejected before serialization
* Disabled MCP Clients on Virtual Keys - Each mcp_configs entry on a virtual key now shows its MCP client's disabled value, and the docs explain that a disabled client offers no tools even when the key lists it
* MCP Library Additions - FXMacroData and Parlel are added to the community MCP library (thanks [@roberttidball](https://github.com/roberttidball)!)

## ✨ Features (cont. 18)

* Semantic Cache Scoped by Identity - Semantic cache entries are now scoped to the identity that wrote them: the request's virtual key plus its user, when the request is attributed to one. The scope is part of the params hash, so it covers direct hits and semantic search alike, and a body field named identity_scope cannot claim another identity's scope. The stored cache_key is now the raw value the caller sent (the vk: / raw:vk: rewriting is gone), so DELETE /api/cache/clear-by-key/{cacheKey} clears every identity's entries under that key. New disable_identity_scoping option (default false, UI switch "Scope Cache by Identity") shares entries across identities
* Semantic Cache Skips Tool-Call Responses by Default - Responses that carry client-executed tool calls (chat tool_calls, Responses function_call, custom_tool_call, computer_call, local_shell_call, mcp_call, mcp_approval_request) are no longer written to the semantic cache unless cache_tool_call_responses is true. Server-side tool items such as web search are still cached
* Semantic Cache Response Headers - Responses that went through a semantic cache lookup now carry x-bifrost-cache-* headers mirroring cache_debug: x-bifrost-cache-hit (always sent when a lookup ran), plus -id, -hit-type, -hit-latency-ms, -requested-provider, -requested-model, -similarity, -threshold, -provider-used, -model-used and -input-tokens when known. This works on streams and on the Anthropic, GenAI, Bedrock and Cohere routes, whose bodies have no extra_fields
* Trace Failure Attributes and End-to-End TTFT - The root span now carries bifrost.error.type, error.type, gen_ai.error, gen_ai.error.code and the HTTP status, including for requests rejected before dispatch, and streaming requests get an end-to-end time-to-first-token attribute that includes queueing, plugins and key selection
