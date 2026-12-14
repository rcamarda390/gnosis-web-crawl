---
title: "Code Mode: 2. readToolFile"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/code-mode.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Code Mode: 2. readToolFile."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-code-mode.md
  - by-subject/bifrost/mcp/bifrost-mcp-code-mode-5.md
  - by-subject/bifrost/mcp/bifrost-mcp-code-mode-7.md
---

# Code Mode

> Source: https://docs.getbifrost.ai/mcp/code-mode.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Code Mode: 2. readToolFile.

## 2. readToolFile

Reads a virtual .pyi file to get compact Python function signatures for tools.

Parameters:

* fileName (required): Path like servers/youtube.pyi or servers/youtube/search.pyi
* startLine (optional): 1-based starting line for partial reads
* endLine (optional): 1-based ending line for partial reads

Example output:

```python theme={null}
# youtube server tools
# Usage: youtube.tool_name(param=value)
# Results: the decoded JSON when the server sends JSON (a dict or list, or a number, bool or None), otherwise a str.
# json.decode(s) parses a str that holds JSON; plain text raises.
# A call that fails returns an error value: check hasattr(r, "error"); r.error holds the message, and fail(r.error) stops the run.
# For detailed docs: use getToolDocs(server="youtube", tool="tool_name")
#
# ---- server instructions (from the upstream handshake) ----
# Prefer search for discovery; call get_video only with an id search returned.
# ---- end server instructions ----

def search(query: str, maxResults: int = None) -> dict:  # Search for videos
def get_video(id: str) -> dict:  # Get video details
```

If the server described how its tools should be used when it connected, that guidance appears
above the signatures, so the model reads it right before writing the call. Servers that said
nothing contribute no block. listToolFiles names which servers have guidance, and getToolDocs
repeats it alongside the full tool documentation. Long guidance is trimmed to the server's
instruction limit.

This is the only place a code mode server's guidance appears; the server instructions only name
the server. Its guidance is deliberately left out of the aggregate that non-code-mode servers
contribute to (see
[Server Instructions](by-subject/bifrost/mcp/bifrost-mcp-overview.md)), which every request carries: in code
mode that would describe tools the model was not given, and would put back a per-server prompt
cost that code mode exists to remove.

## 3. getToolDocs

Get detailed documentation for a specific tool when the compact signature from readToolFile is not sufficient.

Parameters:

* server (required): The server name (e.g., "youtube")
* tool (required): The tool name (e.g., "search")

Example output:

## 3. getToolDocs (cont. 1)

```python theme={null}
# ============================================================================
# Documentation for youtube.search tool
# ============================================================================
#
# USAGE INSTRUCTIONS:
# Call tools using: result = youtube.tool_name(param=value)
# No async/await needed - calls are synchronous.
#
# CRITICAL - HANDLING RESPONSES:
# A tool returns the decoded JSON when the server sends JSON: a dict or list,
# or a number, bool or None. Any other text arrives as a str.
# 1. Check the shape, not the whole value: print(type(r)), and print(sorted(r.keys())) for a dict.
#    Printing a whole response puts all of it into your context.
# 2. dict: r["key"] or r.get("key", default), never r.key. list: r[0].
# 3. str holding JSON, often a field: data = json.decode(r["body"]); plain text raises.
#
# FAILED CALLS:
# A call that fails returns an error value, not a result: hasattr(r, "error") is True and
# r.error holds the message. Call fail(r.error) to stop the run, or skip it and carry on.
#
# Common errors: key "x" not in dict, dict has no .x field or method, string index
# Fix: check type(r) first, then index the shape you actually got
# ============================================================================

def search(query: str, maxResults: int = None) -> dict:
    """
    Search for videos on YouTube.

    Args:
        query (str): Search query (required)
        maxResults (int): Max results to return (optional)

    Returns:
        The decoded JSON (usually a dict or list; a number, bool or None for a
        bare value), or a str when the server's text is not JSON.
        Check type(result) before indexing it.

    Example:
        result = youtube.search(query="...")
        print(type(result))  # check the shape before indexing it
        value = result.get("key") if type(result) == "dict" else result
    """
    ...
```
