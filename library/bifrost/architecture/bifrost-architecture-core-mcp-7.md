---
title: "Model Context Protocol (MCP): Virtual File System (VFS)"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/core/mcp.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Model Context Protocol (MCP): Virtual File System (VFS)."
relates_to:
  - by-subject/bifrost/architecture/bifrost-architecture-core-mcp.md
  - by-subject/bifrost/architecture/bifrost-architecture-core-mcp-6.md
  - by-subject/bifrost/architecture/bifrost-architecture-core-mcp-8.md
---

# Model Context Protocol (MCP)

> Source: https://docs.getbifrost.ai/architecture/core/mcp.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Model Context Protocol (MCP): Virtual File System (VFS).

## Virtual File System (VFS)

Code Mode generates Python stub files (.pyi) for all connected MCP tools, providing compact function signatures:

> [tab] Server-Level Binding
>
> When code_mode_binding_level: "server" (default), tools are grouped by MCP client:
>
> ```
> servers/
> ├── filesystem.pyi      → All filesystem tools
> ├── web_search.pyi      → All web search tools
> └── database.pyi        → All database tools
> ```
>
> Generated Stub Example:
>
> ```python theme={null}
> # servers/filesystem.pyi
> # Usage: filesystem.tool_name(param=value)
> # For detailed docs: use getToolDocs(server="filesystem", tool="tool_name")
>
> def read_file(path: str) -> dict:  # Read contents of a file
> def write_file(path: str, content: str) -> dict:  # Write content to a file
> def list_directory(path: str) -> dict:  # List directory contents
> ```
>
> Usage in Code:
>
> ```python theme={null}
> files = filesystem.list_directory(path=".")
> content = filesystem.read_file(path=files["entries"][0])
> result = content
> ```

> [tab] Tool-Level Binding
>
> When code_mode_binding_level: "tool", each tool gets its own file:
>
> ```
> servers/
> ├── filesystem/
> │   ├── read_file.pyi
> │   ├── write_file.pyi
> │   └── list_directory.pyi
> ├── web_search/
> │   └── search.pyi
> └── database/
>     └── query.pyi
> ```
>
> Generated Stub Example:
>
> ```python theme={null}
> # servers/filesystem/read_file.pyi
> # Usage: filesystem.read_file(param=value)
>
> def read_file(path: str) -> dict:  # Read contents of a file
> ```
>
> Usage in Code:
>
> ```python theme={null}
> content = filesystem.read_file(path="config.json")
> result = content
> ```

## Code Execution Flow

```mermaid theme={null}
sequenceDiagram
    participant LLM as 🤖 LLM
    participant CM as 📝 Code Mode Handler
    participant VM as 🖥️ Starlark Interpreter
    participant TM as 🔧 Tools Manager
    participant MCP as 🌐 MCP Servers

    LLM->>CM: executeToolCode({ code: "..." })
    CM->>VM: Initialize sandbox
    CM->>VM: Inject tool bindings
    CM->>VM: Execute Python code

    loop For each tool call in code
        VM->>TM: server.tool(param=value)
        TM->>MCP: Execute tool
        MCP-->>TM: Tool result
        TM-->>VM: Return result
    end

    VM-->>CM: Execution result
    CM-->>LLM: { result, logs }
```

## Starlark Sandbox

The code execution environment is carefully sandboxed using Starlark, a Python-like language designed for configuration and embedded scripting:

> [accordion] Available Features
>
> * ✅ Python-like syntax - Familiar Python syntax and semantics
> * ✅ Synchronous calls - No async/await needed, direct function calls
> * ✅ List comprehensions - [x for x in items if condition]
> * ✅ print() - Output captured and returned in logs
> * ✅ Dict/List operations - Standard Python data structures
> * ✅ Tool bindings - All connected MCP tools as globals

> [accordion] Restricted Features
>
> * ❌ Imports - No import statements (tools are pre-bound)
> * ❌ Classes - Use dicts and functions instead
> * ❌ File I/O - No direct filesystem access (use MCP tools)
> * ❌ Network - No direct network access (use MCP tools)
> * ❌ Randomness/Time - Deterministic execution only

## Code Mode Security Model

```mermaid theme={null}
graph TB
    subgraph "Security Layers"
        L1["🔒 Code Validation<br/>Syntax checking before execution"]
        L2["🛡️ Sandboxed Runtime<br/>No external module access"]
        L3["⏱️ Execution Timeout<br/>Bounded runtime"]
        L4["🔐 Tool ACL<br/>Only allowed tools accessible"]
    end

    subgraph "Execution Boundaries"
        B1["No filesystem access<br/>(except via MCP tools)"]
        B2["No network access<br/>(except via MCP tools)"]
        B3["No process spawning"]
        B4["Memory isolation enforced"]
    end

    L1 --> L2 --> L3 --> L4
    L4 --> B1
    L4 --> B2
    L4 --> B3
    L4 --> B4
```
