---
title: "Model Context Protocol (MCP): **Code Mode Security Model**"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/core/mcp.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Model Context Protocol (MCP): **Code Mode Security Model**."
relates_to: ["bifrost-architecture-core-mcp", "bifrost-architecture-core-mcp-7", "bifrost-architecture-core-mcp-9"]
---

# Model Context Protocol (MCP)

> Source: https://docs.getbifrost.ai/architecture/core/mcp.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Model Context Protocol (MCP): **Code Mode Security Model**.

## **Code Mode Security Model**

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

## **Code Mode Configuration**

<Tabs>
  <Tab title="Gateway (config.json)">
    ```json theme={null}
    {
      "mcp": {
        "client_configs": [
          {
            "name": "filesystem",
            "is_code_mode_client": true,
            "connection_type": "stdio",
            "stdio_config": {
              "command": "npx",
              "args": ["-y", "@anthropic/mcp-filesystem"]
            },
            "tools_to_execute": ["*"]
          }
        ],
        "tool_manager_config": {
          "code_mode_binding_level": "server",
          "tool_execution_timeout": "30s"
        }
      }
    }
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    mcpConfig := &schemas.MCPConfig{
        ClientConfigs: []schemas.MCPClientConfig{
            {
                Name:             "filesystem",
                IsCodeModeClient: true,
                ConnectionType:   schemas.MCPConnectionTypeSTDIO,
                StdioConfig: &schemas.MCPStdioConfig{
                    Command: "npx",
                    Args:    []string{"-y", "@anthropic/mcp-filesystem"},
                },
                ToolsToExecute: []string{"*"},
            },
        },
        ToolManagerConfig: &schemas.MCPToolManagerConfig{
            CodeModeBindingLevel: schemas.CodeModeBindingLevelServer,
            ToolExecutionTimeout: 30 * time.Second,
        },
    }
    ```
  </Tab>
</Tabs>

## **Code Mode vs Agent Mode**

| Aspect | Agent Mode | Code Mode |
| - | - | - |
| **Execution Model** | LLM decides one tool at a time | LLM writes code orchestrating multiple tools |
| **Iterations** | Multiple LLM round-trips | Single LLM call, code handles orchestration |
| **Complexity** | Simple tool chains | Complex workflows with conditionals/loops |
| **Latency** | Higher (multiple LLM calls) | Lower (single LLM call + code execution) |
| **Control** | Per-tool approval possible | Code runs atomically |
| **Best For** | Interactive agents | Batch operations, complex data processing |

***

## **Common Integration Scenarios**

**1. Filesystem Operations**

* **Tools:** `list_files`, `read_file`, `write_file`, `create_directory`
* **Use Cases:** Code analysis, document processing, file management
* **Security:** Sandboxed file access, path validation, permission checks
* **Performance:** Local execution for fast file operations

**2. Web Search & Information Retrieval**

* **Tools:** `web_search`, `fetch_url`, `extract_content`, `summarize`
* **Use Cases:** Research assistance, fact-checking, content gathering
* **Integration:** External search APIs, content parsing services
* **Caching:** Response caching for repeated queries

**3. Database Operations**

* **Tools:** `query_database`, `insert_record`, `update_record`, `schema_info`
* **Use Cases:** Data analysis, report generation, database administration
* **Security:** Read-only access by default, query validation, injection prevention
* **Performance:** Connection pooling, query optimization

**4. API Integrations**

* **Tools:** Custom business logic tools, third-party service integration
* **Use Cases:** CRM operations, payment processing, notification sending
* **Authentication:** API key management, OAuth token handling
* **Error Handling:** Retry logic, fallback mechanisms
