---
title: "Tool Filtering: Advanced: Context-Based Filtering"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/filtering.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Tool Filtering: Advanced: Context-Based Filtering."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-filtering.md
  - by-subject/bifrost/mcp/bifrost-mcp-filtering-3.md
---

# Tool Filtering

> Source: https://docs.getbifrost.ai/mcp/filtering.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Tool Filtering: Advanced: Context-Based Filtering.

## Advanced: Context-Based Filtering

For SDK users, filtering can be applied at the context level, enabling per-request tool customization:

### Go SDK Context Filtering

```go theme={null}
import (
    "context"
    "github.com/maximhq/bifrost/core/schemas"
)

// Filter to specific clients
ctx := context.WithValue(
    context.Background(),
    schemas.BifrostContextKey("mcp-include-clients"),
    []string{"filesystem", "web_search"},
)

// Or filter to specific tools
ctx = context.WithValue(
    ctx,
    schemas.BifrostContextKey("mcp-include-tools"),
    []string{"filesystem-read_file", "web_search-search"},
)

// Request will only see filtered tools
response, _ := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), request)
```

### Filter Precedence

When multiple filters apply, they combine as an intersection (AND logic):

```
Client Config Tools ∩ Request Filters ∩ VK Filters = Available Tools
```

Example:

* Client config allows: \[read\_file, write\_file, delete\_file]
* Request header specifies: \[read\_file, write\_file]
* VK config restricts to: \[read\_file]
* Result: Only \[read\_file] available

## Debugging Tool Availability

### Check Available Tools

Gateway API:

```bash theme={null}
curl http://localhost:8080/api/mcp/clients
```

Response shows tools per client:

```json theme={null}
[
  {
    "config": { "name": "filesystem", "tools_to_execute": ["read_file", "write_file"] },
    "tools": [
      { "name": "read_file", "description": "Read file contents" },
      { "name": "write_file", "description": "Write to file" }
    ],
    "state": "healthy"
  }
]
```

### Check What LLM Receives

The tools included in a chat request depend on all active filters. To see what tools are available for a specific request, check the request body sent to the LLM provider in your logs or observability platform.

## Next Steps

> [card] [Virtual Key MCP Tools](by-subject/bifrost/features/bifrost-features-governance-mcp-tools.md)
>
> Detailed VK tool configuration

> [card] [Agent Mode](by-subject/bifrost/mcp/bifrost-mcp-agent-mode.md)
>
> Configure auto-execution for filtered tools
