---
title: "Code Mode: How Validation Works"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/code-mode.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Code Mode: How Validation Works."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-code-mode.md
  - by-subject/bifrost/mcp/bifrost-mcp-code-mode-7.md
  - by-subject/bifrost/mcp/bifrost-mcp-code-mode-9.md
---

# Code Mode

> Source: https://docs.getbifrost.ai/mcp/code-mode.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Code Mode: How Validation Works.

## How Validation Works

Validation happens at two points, and only the second one is the actual security guarantee:

1. Pre-flight (heuristic, decides whether to ask before running). When executeToolCode is
   called in agent mode, Bifrost scans the generated code's source text for serverName.toolName()
   calls and checks each against tools_to_auto_execute for that server. If every call it can
   identify is allowed, the code runs immediately without prompting; otherwise it's returned to
   the user for approval first. This is a best-effort scan over source text, not a full parse - it
   can only recognize the literal server.tool(...) call shape.
2. At each tool call, while the code is running (authoritative). Every time the running code
   actually invokes a tool - however it was referenced, including indirection a text scan can't
   see, like getattr(server, name)(...) or a dispatch table - Bifrost checks that specific tool
   again before making the call. When the code is running unattended in the agent loop, a tool
   not in tools_to_auto_execute is refused at that moment, regardless of how it was called or
   whether the pre-flight scan let the code run without asking. This is what makes the guarantee
   below hold even for code the pre-flight step couldn't fully analyze. If a plugin pre-hook
   rewrites the tool name, the rewritten name is the one checked.

Code that was returned for approval and then executed by your application (for example through
/v1/mcp/tool/execute) is not held to tools_to_auto_execute: approving it is the human
decision that list asks for. Every nested call is still limited to tools_to_execute.

Example:

```json theme={null}
{
  "name": "youtube",
  "tools_to_execute": ["*"],
  "tools_to_auto_execute": ["search"],
  "is_code_mode_client": true
}
```

## How Validation Works (cont. 1)

```python theme={null}
# This code WILL auto-execute (only uses search)
results = youtube.search(query="AI")
result = results

# This code will NOT auto-execute (uses delete_video which is not in auto-execute list)
youtube.delete_video(id="abc123")
```

## Available APIs

| Available | Not Available |
| - | - |
| Python-like syntax | import statements |
| Synchronous tool calls | Classes (use dicts) |
| print() for logging | File I/O |
| Dict/List operations | Network access |
| List comprehensions | random, time modules |
| json (json.decode, json.encode) and math modules, predeclared | |

A code mode server named json or math keeps its name in the sandbox, and the module of that name is then unavailable to scripts.

## Tool Results Inside a Script

A nested tool call hands the script a value, not text:

| The server returns | The script receives |
| - | - |
| structuredContent | That object, as a dict. The text blocks beside it are ignored |
| One text block holding JSON | The decoded dict, list or scalar |
| Several text blocks, each holding JSON | A list with one element per block |
| JSON wrapped in a JSON string ("{\"a\": 1}") | The decoded object or array. A wrapped scalar such as "123" stays a str |
| Any other text | A str, as sent. json.decode parses a str that holds JSON and raises on plain text |
| isError: true | An error value: hasattr(r, "error") is True and r.error holds the message, without a leading Error: . Returned as-is it becomes {"error": "<message>"}. The script keeps running and decides what the failure means |
| Text starting with Error: , without isError | Nothing: the call raises, the script stops, and the error message is returned to the model |

Responses stay inside the sandbox: the model sees only the script's print output and its result. A nested call that answered with isError is the exception: the reply notes it as [TOOL] server.tool returned an error: <message>, and a run that finishes ends with Execution completed, but N nested tool calls failed. rather than claiming a clean run.
