---
title: "Request Flow: Stage 3: Plugin Pipeline Processing"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/core/request-flow.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Request Flow: Stage 3: Plugin Pipeline Processing."
relates_to:
  - by-subject/bifrost/architecture/bifrost-architecture-core-request-flow.md
  - by-subject/bifrost/architecture/bifrost-architecture-core-request-flow-3.md
---

# Request Flow

> Source: https://docs.getbifrost.ai/architecture/core/request-flow.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Request Flow: Stage 3: Plugin Pipeline Processing.

## Stage 3: Plugin Pipeline Processing

### Pre-Processing Hooks

```mermaid theme={null}
sequenceDiagram
    participant Request
    participant AuthPlugin
    participant RateLimitPlugin
    participant TransformPlugin
    participant Core

    Request->>AuthPlugin: ProcessRequest()
    AuthPlugin->>AuthPlugin: Validate API Key
    AuthPlugin->>RateLimitPlugin: Authorized Request

    RateLimitPlugin->>RateLimitPlugin: Check Rate Limits
    RateLimitPlugin->>TransformPlugin: Allowed Request

    TransformPlugin->>TransformPlugin: Modify Request
    TransformPlugin->>Core: Final Request
```

Plugin Execution Model:

```go theme={null}
type PluginManager struct {
    plugins []Plugin
}

func (pm *PluginManager) ExecutePreHooks(
    ctx BifrostContext,
    req *BifrostRequest,
) (*BifrostRequest, *BifrostError) {
    for _, plugin := range pm.plugins {
        modifiedReq, err := plugin.ProcessRequest(ctx, req)
        if err != nil {
            return nil, err
        }
        req = modifiedReq
    }
    return req, nil
}
```

Plugin Types & Performance:

| Plugin Type | Processing Time | Memory Impact | Failure Mode |
| - | - | - | - |
| Authentication | \~1-5μs | Minimal | Reject request |
| Rate Limiting | \~500ns | Cache-based | Throttle/reject |
| Request Transform | \~2-10μs | Copy-on-write | Continue with original |
| Monitoring | \~200ns | Append-only | Continue silently |

## Stage 4: MCP Tool Discovery & Integration

### Tool Discovery Process

```mermaid theme={null}
flowchart TD
    Request[Request with Model] --> MCPCheck{MCP Enabled?}
    MCPCheck -->|No| SkipMCP[Skip MCP Processing]
    MCPCheck -->|Yes| ClientLookup[MCP Client Lookup]

    ClientLookup --> ToolFilter[Tool Filtering]
    ToolFilter --> ToolInject[Inject Tools into Request]

    ToolFilter --> IncludeCheck{Include Filter?}
    ToolFilter --> ExcludeCheck{Exclude Filter?}

    IncludeCheck -->|Yes| IncludeTools[Include Specified Tools]
    IncludeCheck -->|No| AllTools[Include All Tools]

    ExcludeCheck -->|Yes| RemoveTools[Remove Excluded Tools]
    ExcludeCheck -->|No| KeepFiltered[Keep Filtered Tools]

    IncludeTools --> ToolInject
    AllTools --> ToolInject
    RemoveTools --> ToolInject
    KeepFiltered --> ToolInject

    ToolInject --> EnhancedRequest[Request with Tools]
    SkipMCP --> EnhancedRequest
```

Tool Integration Algorithm:

```go theme={null}
func (mcpm *MCPManager) EnhanceRequest(
    ctx BifrostContext,
    req *BifrostChatRequest,
) (*BifrostRequest, error) {
    // Extract tool filtering from context
    includeClients := ctx.GetStringSlice("mcp-include-clients")
    includeTools := ctx.GetStringSlice("mcp-include-tools")

    // Get available tools
    availableTools := mcpm.getAvailableTools(includeClients)

    // Filter tools
    filteredTools := mcpm.filterTools(availableTools, includeTools)

    // Inject into request
    if req.Params == nil {
        req.Params = &ChatParameters{}
    }
    req.Params.Tools = append(req.Params.Tools, filteredTools...)

    return req, nil
}
```

MCP Performance Impact:

* Tool Discovery: \~100-500μs (cached after first request)
* Tool Filtering: \~50-200ns per tool
* Request Enhancement: \~1-5μs depending on tool count
