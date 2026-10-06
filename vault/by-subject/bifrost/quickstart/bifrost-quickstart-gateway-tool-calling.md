---
title: "Tool Calling"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/tool-calling.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Tool Calling."
relates_to: ["bifrost-quickstart-gateway-tool-calling-2"]
---

# Tool Calling

> Source: https://docs.getbifrost.ai/quickstart/gateway/tool-calling.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Tool Calling.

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

**Response includes tool calls:**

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

<Tabs group="tool-calling">
  <Tab title="Using Web UI">
    <img src="https://mintcdn.com/bifrost/_ilYf7u7HJP58LQG/media/ui-mcp-new-server.png?fit=max&auto=format&n=_ilYf7u7HJP58LQG&q=85&s=0158ff55a228d790c9d77432269a1c2f" alt="MCP Configuration Interface" width="3492" height="2358" data-path="media/ui-mcp-new-server.png" />

    1. Go to **[http://localhost:8080](http://localhost:8080)**
    2. Navigate to **"MCP Clients"** in the sidebar
    3. Click **"Add MCP Client"**
    4. Enter server details and save
  </Tab>

  <Tab title="Using API">
    ```bash theme={null}
    curl --location 'http://localhost:8080/api/mcp/client' \
    --header 'Content-Type: application/json' \
    --data '{
        "name": "filesystem",
        "connection_type": "stdio",
        "stdio_config": {
            "command": ["npx", "@modelcontextprotocol/server-filesystem", "/tmp"],
            "args": []
        }
    }'
    ```

    **List configured MCP clients:**

    ```bash theme={null}
    curl --location 'http://localhost:8080/api/mcp/clients'
    ```
  </Tab>

  <Tab title="Using config.json">
    ```json theme={null}
    {
        "mcp": {
            "client_configs": [
                {
                    "name": "filesystem",
                    "connection_type": "stdio",
                    "stdio_config": {
                        "command": ["npx", "@modelcontextprotocol/server-filesystem", "/tmp"],
                        "args": []
                    }
                },
                {
                    "name": "youtube-search",
                    "connection_type": "http",
                    "connection_string": "http://your-youtube-mcp-url"
                }
            ]
        }
    }
    ```
  </Tab>
</Tabs>
