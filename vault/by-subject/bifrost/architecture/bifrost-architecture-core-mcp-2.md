---
title: "Model Context Protocol (MCP): **Connection Type Details**"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/core/mcp.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Model Context Protocol (MCP): **Connection Type Details**."
relates_to: ["bifrost-architecture-core-mcp", "bifrost-architecture-core-mcp-3"]
---

# Model Context Protocol (MCP)

> Source: https://docs.getbifrost.ai/architecture/core/mcp.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Model Context Protocol (MCP): **Connection Type Details**.

## **Connection Type Details**

**InProcess Connections (In-Memory Tools):**

* **Use Case:** Embedded tools, high-performance operations, testing
* **Performance:** Lowest possible latency (\~0.1ms) with no IPC overhead
* **Security:** Highest security as tools run in the same process
* **Limitations:** Go package only, cannot be configured via JSON

**STDIO Connections (Local Tools):**

* **Use Case:** Command-line tools, local scripts, filesystem operations
* **Performance:** Low latency (\~1-10ms) due to local execution
* **Security:** High security with full local control
* **Limitations:** Single-server deployment, resource sharing

**HTTP Connections (Remote Services):**

* **Use Case:** Web APIs, microservices, cloud functions
* **Performance:** Network-dependent latency (\~10-500ms)
* **Security:** Configurable with authentication and encryption
* **Advantages:** Scalable, multi-server deployment, service isolation

**SSE Connections (Streaming Tools):**

* **Use Case:** Real-time data feeds, live monitoring, event streams
* **Performance:** Variable latency depending on stream frequency
* **Security:** Similar to HTTP with streaming capabilities
* **Benefits:** Real-time updates, persistent connections, event-driven

> **MCP Configuration:** [MCP Setup Guide →](../../mcp/overview)

***

## **Dynamic Tool Discovery Process**

The MCP system discovers tools at runtime rather than requiring static configuration, enabling flexible and adaptive tool availability:

```mermaid theme={null}
sequenceDiagram
    participant Bifrost
    participant MCPManager
    participant MCPServer
    participant ToolRegistry
    participant AIModel

    Note over Bifrost: System Startup
    Bifrost->>MCPManager: Initialize MCP System
    MCPManager->>MCPServer: Establish Connection
    MCPServer-->>MCPManager: Connection Ready

    MCPManager->>MCPServer: List Available Tools
    MCPServer-->>MCPManager: Tool Definitions
    MCPManager->>ToolRegistry: Register Tools

    Note over Bifrost: Runtime Request Processing
    AIModel->>MCPManager: Request Available Tools
    MCPManager->>ToolRegistry: Query Tools
    ToolRegistry-->>MCPManager: Filtered Tool List
    MCPManager-->>AIModel: Available Tools

    AIModel->>MCPManager: Execute Tool Call
    MCPManager->>MCPServer: Tool Invocation
    MCPServer->>MCPServer: Execute Tool Logic
    MCPServer-->>MCPManager: Tool Result
    MCPManager-->>AIModel: Enhanced Response
```

## **Tool Registry Management**

**Registration Process:**

1. **Connection Establishment** - MCP client connects to configured servers
2. **Capability Exchange** - Server announces available tools and schemas
3. **Tool Validation** - Bifrost validates tool definitions and security
4. **Registry Update** - Tools are registered in the internal tool registry
5. **Availability Notification** - Tools become available for AI model use

**Registry Features:**

* **Dynamic Updates** - Tools can be added/removed during runtime
* **Version Management** - Support for tool versioning and compatibility
* **Access Control** - Request-level tool filtering and permissions
* **Health Monitoring** - Continuous tool availability checking

**Tool Metadata Structure:**

* **Name & Description** - Human-readable tool identification
* **Parameters Schema** - JSON schema for tool input validation
* **Return Schema** - Expected response format definition
* **Capabilities** - Tool feature flags and limitations
* **Authentication** - Required credentials and permissions

***
