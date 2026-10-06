---
title: "Tool Calling: Connecting to MCP Servers (cont. 1)"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/tool-calling.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Tool Calling: Connecting to MCP Servers (cont. 1)."
relates_to: ["bifrost-quickstart-gateway-tool-calling"]
---

# Tool Calling

> Source: https://docs.getbifrost.ai/quickstart/gateway/tool-calling.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Tool Calling: Connecting to MCP Servers (cont. 1).

## Connecting to MCP Servers (cont. 1)

Read more about MCP connections and advanced end to end tool execution in the [MCP Features](../../mcp/overview) section.

## Tool Choice Options

Control how the AI uses tools:

```bash theme={null}
# Force use of specific tool
"tool_choice": {
    "type": "function",
    "function": {"name": "calculator"}
}

# Let AI decide automatically (default)
"tool_choice": "auto"

# Disable tool usage
"tool_choice": "none"
```

## Next Steps

Now that you understand tool calling, explore these related topics:

### Essential Topics

* **[Multimodal AI](./multimodal)** - Process images, audio, and multimedia content
* **[Streaming Responses](./streaming)** - Real-time response generation with tool calls
* **[Provider Configuration](./provider-configuration)** - Multiple providers for redundancy
* **[Integrations](./integrations)** - Drop-in compatibility with existing SDKs

### Advanced Topics

* **[MCP Features](../../mcp/overview)** - Advanced MCP server management and configuration
* **[Core Features](../../features/drop-in-replacement)** - Advanced Bifrost capabilities
* **[Architecture](../../architecture/core/request-flow)** - How Bifrost works internally

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
