---
title: "Code Mode: 3. getToolDocs"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/code-mode.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Code Mode: 3. getToolDocs."
relates_to: ["bifrost-mcp-code-mode", "bifrost-mcp-code-mode-4", "bifrost-mcp-code-mode-6"]
---

# Code Mode

> Source: https://docs.getbifrost.ai/mcp/code-mode.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Code Mode: 3. getToolDocs.

## 3. getToolDocs

Get detailed documentation for a specific tool when the compact signature from `readToolFile` is not sufficient.

**Parameters:**

* `server` (required): The server name (e.g., `"youtube"`)
* `tool` (required): The tool name (e.g., `"search"`)

**Example output:**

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
# Tool responses are dicts. To avoid runtime errors:
# 1. Use print(result) to inspect the response structure first
# 2. Access dict values with brackets: result["key"] NOT result.key
# 3. Use .get() for safe access: result.get("key", default)
# ============================================================================

def search(query: str, maxResults: int = None) -> dict:
    """
    Search for videos on YouTube.

    Args:
        query (str): Search query (required)
        maxResults (int): Max results to return (optional)

    Returns:
        dict: Response from the tool. Structure varies by tool.
              Use print(result) to inspect the actual structure.

    Example:
        result = youtube.search(query="...")
        print(result)  # Always inspect response first!
        value = result.get("key", default)  # Safe access
    """
    ...
```

## 4. executeToolCode

Executes Python code in a sandboxed Starlark interpreter with access to all code mode server tools.

**Parameters:**

* `code` (required): Python code to execute

**Execution Environment:**

* Python code runs in a Starlark interpreter (Python subset)
* All code mode servers are exposed as global objects (e.g., `youtube`, `filesystem`)
* Tool calls are **synchronous** - no async/await needed
* Use `print()` for logging (output captured in logs)
* Assign to `result` variable to return a value
* Tool execution timeout applies (default 30s)

**Syntax notes:**

* Use keyword arguments: `server.tool(param="value")` NOT `server.tool({"param": "value"})`
* Access dict values with brackets: `result["key"]` NOT `result.key`
* List comprehensions work: `[x for x in items if x["active"]]`

**Example code:**

```python theme={null}
# Search YouTube and return formatted results
results = youtube.search(query="AI news", maxResults=5)
titles = [item["snippet"]["title"] for item in results["items"]]
print("Found", len(titles), "videos")
result = {"titles": titles, "count": len(titles)}
```

***

## Binding Levels

Code Mode supports two binding levels that control how tools are organized in the virtual file system:

## Server-Level Binding (Default)

All tools from a server are grouped into a single `.pyi` file.

```
servers/
  youtube.pyi        ← Contains all youtube tools
  filesystem.pyi     ← Contains all filesystem tools
```

**Best for:**

* Servers with few tools
* When you want to see all tools at once
* Simpler discovery workflow

## Tool-Level Binding

Each tool gets its own `.pyi` file.

```
servers/
  youtube/
    search.pyi
    get_video.pyi
    get_channel.pyi
  filesystem/
    read_file.pyi
    write_file.pyi
    list_directory.pyi
```

**Best for:**

* Servers with many tools
* When tools have large/complex schemas
* More focused documentation per tool
