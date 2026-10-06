---
title: "Model Context Protocol (MCP): **Mixed Tool Response Format**"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/core/mcp.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Model Context Protocol (MCP): **Mixed Tool Response Format**."
relates_to: ["bifrost-architecture-core-mcp", "bifrost-architecture-core-mcp-5", "bifrost-architecture-core-mcp-7"]
---

# Model Context Protocol (MCP)

> Source: https://docs.getbifrost.ai/architecture/core/mcp.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Model Context Protocol (MCP): **Mixed Tool Response Format**.

## **Mixed Tool Response Format**

When a response contains both auto-executable and non-auto-executable tools, the agent creates a special response format:

<AccordionGroup>
  <Accordion title="Chat API Response Format" icon="message" defaultOpen>
    ```json theme={null}
    {
      "id": "chatcmpl-abc123",
      "choices": [{
        "index": 0,
        "finish_reason": "stop",
        "message": {
          "role": "assistant",
          "content": "The Output from allowed tools calls is - {\"filesystem_read_file\":\"file contents here\",\"filesystem_list_directory\":\"[\\\"file1.txt\\\",\\\"file2.txt\\\"]\"}\n\nNow I shall call these tools next...",
          "tool_calls": [
            {
              "id": "call_write_123",
              "type": "function",
              "function": {
                "name": "filesystem_write_file",
                "arguments": "{\"path\":\"output.txt\",\"content\":\"...\"}"
              }
            }
          ]
        }
      }]
    }
    ```

    <Note>
      The `content` field contains JSON-formatted results from auto-executed tools. The `tool_calls` array contains only non-auto-executable tools awaiting approval. Setting `finish_reason` to `"stop"` ensures the agent loop exits.
    </Note>
  </Accordion>

  <Accordion title="Responses API Format" icon="code">
    ```json theme={null}
    {
      "id": "resp-abc123",
      "output": [
        {
          "type": "message",
          "role": "assistant",
          "content": [{
            "type": "text",
            "text": "The Output from allowed tools calls is - {...}\n\nNow I shall call these tools next..."
          }]
        },
        {
          "type": "function_call",
          "role": "assistant",
          "call_id": "call_write_123",
          "name": "filesystem_write_file",
          "arguments": "{\"path\":\"output.txt\",\"content\":\"...\"}"
        }
      ]
    }
    ```
  </Accordion>
</AccordionGroup>

## **Agent Depth Control**

The `max_agent_depth` setting prevents infinite loops and controls resource usage:

```mermaid theme={null}
graph LR
    subgraph "Depth Tracking"
        D0["Depth 0<br/>Initial Request"] --> D1["Depth 1<br/>First tool execution"]
        D1 --> D2["Depth 2<br/>Second iteration"]
        D2 --> D3["Depth 3<br/>..."]
        D3 --> DN["Depth N<br/>Max reached"]
    end

    DN --> EXIT["🛑 Force Exit<br/>Return current state"]

    subgraph "Configuration"
        CFG["MCPToolManagerConfig"]
        CFG --> MAX["max_agent_depth: 10<br/>(default)"]
        CFG --> TIMEOUT["tool_execution_timeout:<br/>30s per tool"]
    end
```

<Warning>
  When max depth is reached, the response may contain pending tool calls that weren't executed. Your application should handle this gracefully.
</Warning>

***

## Code Mode Architecture

Code Mode enables AI models to write and execute Python code (Starlark) that orchestrates multiple MCP tools in a single request. This provides a powerful meta-layer for complex multi-tool workflows.

## **Code Mode System Overview**

```mermaid theme={null}
graph TB
    subgraph "Code Mode Components"
        VM["🖥️ Starlark Interpreter<br/>Python-like Runtime"]
        VFS["📁 Virtual File System<br/>Tool Definitions as .pyi"]
        EXEC["⚙️ Code Executor<br/>Sandboxed Execution"]
    end

    subgraph "Meta Tools"
        LIST["listToolFiles()<br/>Discover available servers"]
        READ["readToolFile(fileName)<br/>Get tool signatures"]
        DOCS["getToolDocs(server, tool)<br/>Get detailed docs"]
        CODE["executeToolCode(code)<br/>Run Python code"]
    end

    subgraph "MCP Integration"
        TOOLS["🔧 Connected MCP Tools"]
        RESULTS["📊 Tool Results"]
    end

    LLM["🤖 LLM"] --> LIST
    LIST --> VFS
    VFS --> LLM
    LLM --> READ
    READ --> VFS
    VFS --> LLM
    LLM --> DOCS
    DOCS --> VFS
    VFS --> LLM
    LLM --> CODE
    CODE --> VM
    VM --> EXEC
    EXEC --> TOOLS
    TOOLS --> RESULTS
    RESULTS --> LLM

    style VM fill:#e8eaf6
    style VFS fill:#e3f2fd
    style CODE fill:#e8f5e9
```
