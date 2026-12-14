---
title: "Code Mode: Handling Failed Calls"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/code-mode.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Code Mode: Handling Failed Calls."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-code-mode.md
  - by-subject/bifrost/mcp/bifrost-mcp-code-mode-8.md
  - by-subject/bifrost/mcp/bifrost-mcp-code-mode-10.md
---

# Code Mode

> Source: https://docs.getbifrost.ai/mcp/code-mode.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Code Mode: Handling Failed Calls.

## Handling Failed Calls

A run that finishes counts as a success, even when a nested call failed along the way. The script decides whether a failure matters: it can recover and carry on, or call fail() to stop the run, which marks the executeToolCode result as an error.

```python theme={null}
# A failure the script can recover from: fall back, and the run still succeeds.
r = crm.get_contact(id=7)
if hasattr(r, "error"):
    r = crm.search_contacts(query="id:7")
result = r["contacts"][0]["email"]
```

```python theme={null}
# A failure that makes the whole run fail.
r = crm.update_contact(id=7, email="new@acme.com")
if hasattr(r, "error"):
    fail("update failed: " + r.error)
result = "updated"
```

A call that cannot complete at all (a dropped connection or a timeout) always stops the script.

## Runtime Environment Details

Engine: Starlark interpreter (Python subset)

Tool Exposure: Tools from code mode clients are exposed as global objects:

```python theme={null}
# If you have a 'youtube' code mode client with a 'search' tool
results = youtube.search(query="AI news")
```

Code Processing:

1. Code is validated for syntax errors
2. Tool calls are extracted and validated
3. Code executes in-process with a fresh, resource-budgeted Starlark thread
4. Result variable is automatically serialized to JSON

Execution Limits:

Every execution gets its own budget. The limits below are the defaults; each one is configurable (see Configuring Execution Limits). There is no limit on how many executions run concurrently.

| Limit | Field | Default |
| - | - | - |
| Submitted source code size | max_source_bytes | 64 KiB (65536) |
| Computation steps, including work performed inside builtins | max_steps | 1,000,000 |
| Estimated allocation budget, enforced by the interpreter and gateway value converters before allocating | max_memory_bytes | 64 MiB (67108864) |
| Print output (plus a one-line note per failed tool call), including newlines | max_log_bytes | 64 KiB (65536) |
| Nested tool calls | max_tool_calls | 64 |
| Size budget for each tool payload and converted result. Tool result strings count at their raw size; values leaving the interpreter (the result and tool arguments) count conservatively for JSON escaping, containers, and indentation | max_value_bytes | 1 MiB (1048576) |
| Nesting depth of values crossing the tool boundary | max_nesting_depth | 64 |

* Default timeout: 30 seconds per tool execution (tool_execution_timeout)
* Arguments and results must be JSON-compatible values (tuples are converted to arrays) with scalar dictionary keys. Cycles and integers exceeding 4096 bits are always rejected
* Starlark has no direct file system or network APIs. Nested tools run in the gateway with the original request's authorization and tool filters

## Runtime Environment Details (cont. 1)

Execution stays inside the gateway: there is no child-process startup or IPC. The runtime uses Canonical's Starlark implementation with computation, allocation, and cancellation checks. These are cooperative limits on accounted work and allocations, not an OS-enforced limit on gateway RSS. Parsing is bounded by source size; MCP transports and tools retain responsibility for their own network buffers and external work.

Exceeding a limit returns a tool error. Later executions start with a fresh scope and budget. Split large workloads into smaller executions. New host builtins must honor the same budgets and cancellation requirements.
