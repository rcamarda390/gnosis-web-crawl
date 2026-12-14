---
title: "Tool Calling"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/tool-calling.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Tool Calling."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-tool-calling-2.md
---

# Tool Calling

> Source: https://docs.getbifrost.ai/quickstart/gateway/tool-calling.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Tool Calling.

> Enable AI models to use external functions and services by defining tool schemas or connecting to Model Context Protocol (MCP) servers. This allows AI to interact with databases, APIs, file systems, and more.

## Function Calling with Custom Tools

Enable AI models to use external functions by defining tool schemas using OpenAI format. Models can then call these functions automatically based on user requests.

```bash theme={null}
curl --location 'http://localhost:8080/v1/chat/completions' \
--header 'Content-Type: application/json' \
--data '{
    "model": "openai/gpt-4o-mini",
    "messages": [
        {"role": "user", "content": "What is 15 + 27? Use the calculator tool."}
    ],
    "tools": [
        {
            "type": "function",
            "function": {
                "name": "calculator",
                "description": "A calculator tool for basic arithmetic operations",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "operation": {
                            "type": "string",
                            "description": "The operation to perform",
                            "enum": ["add", "subtract", "multiply", "divide"]
                        },
                        "a": {
                            "type": "number",
                            "description": "The first number"
                        },
                        "b": {
                            "type": "number",
                            "description": "The second number"
                        }
                    },
                    "required": ["operation", "a", "b"]
                }
            }
        }
    ],
    "tool_choice": "auto"
}'
```

Response includes tool calls:

```json theme={null}
{
    "choices": [{
        "message": {
            "role": "assistant",
            "tool_calls": [{
                "id": "call_abc123",
                "type": "function",
                "function": {
                    "name": "calculator",
                    "arguments": "{\"operation\":\"add\",\"a\":15,\"b\":27}"
                }
            }]
        }
    }]
}
```

## Connecting to MCP Servers

Connect to Model Context Protocol (MCP) servers to give AI models access to external tools and services without manually defining each function.

> [tab] Using Web UI
>
> MCP Configuration Interface
>
> 1. Go to [http://localhost:8080](http://localhost:8080)
> 2. Navigate to "MCP Clients" in the sidebar
> 3. Click "Add MCP Client"
> 4. Enter server details and save

> [tab] Using API
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/api/mcp/client' \
> --header 'Content-Type: application/json' \
> --data '{
>     "name": "filesystem",
>     "connection_type": "stdio",
>     "stdio_config": {
>         "command": ["npx", "@modelcontextprotocol/server-filesystem", "/tmp"],
>         "args": []
>     }
> }'
> ```
>
> List configured MCP clients:
>
> ```bash theme={null}
> curl --location 'http://localhost:8080/api/mcp/clients'
> ```

> [tab] Using config.json
>
> ```json theme={null}
> {
>     "mcp": {
>         "client_configs": [
>             {
>                 "name": "filesystem",
>                 "connection_type": "stdio",
>                 "stdio_config": {
>                     "command": ["npx", "@modelcontextprotocol/server-filesystem", "/tmp"],
>                     "args": []
>                 }
>             },
>             {
>                 "name": "youtube-search",
>                 "connection_type": "http",
>                 "connection_string": "http://your-youtube-mcp-url"
>             }
>         ]
>     }
> }
> ```

Read more about MCP connections and advanced end to end tool execution in the [MCP Features](by-subject/bifrost/mcp/bifrost-mcp-overview.md) section.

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
