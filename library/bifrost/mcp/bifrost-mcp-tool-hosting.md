---
title: "Tool Hosting"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/tool-hosting.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Tool Hosting."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-tool-hosting-2.md
---

# Tool Hosting

> Source: https://docs.getbifrost.ai/mcp/tool-hosting.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Tool Hosting.

> Register custom tools directly in your Go application without external MCP servers.

> [!NOTE]
>
> This feature is only available when using Bifrost as a Go SDK. It is not available in the Gateway deployment.

> [!TIP]
>
> To expose an existing REST API as tools without writing handlers, use the [OpenAPI connection type](by-subject/bifrost/mcp/bifrost-mcp-openapi-servers.md) instead: Bifrost synthesizes the server from the API's document. Go SDK users register openapimcp.Factory() on MCPConfig.InProcessServerFactory to enable it.

## Overview

Tool Hosting allows you to register custom tools directly within your Go application. These tools run in-process with zero network overhead, making them ideal for:

* Application-specific business logic
* High-performance operations
* Testing and development
* Tools that need access to application state

Bifrost automatically creates an internal MCP server (bifrostInternal) when you register your first tool.

## Step 1: Define Your Tool Schema

Create a schema that describes your tool's parameters:

```go theme={null}
import "github.com/maximhq/bifrost/core/schemas"

// Define the tool schema
calculatorSchema := schemas.ChatTool{
    Type: schemas.ChatToolTypeFunction,
    Function: &schemas.ChatToolFunction{
        Name:        "calculator",
        Description: schemas.Ptr("Perform basic arithmetic operations"),
        Parameters: &schemas.ToolFunctionParameters{
            Type: "object",
            Properties: &schemas.OrderedMap{
                "operation": map[string]interface{}{
                    "type":        "string",
                    "description": "The arithmetic operation to perform",
                    "enum":        []string{"add", "subtract", "multiply", "divide"},
                },
                "a": map[string]interface{}{
                    "type":        "number",
                    "description": "First operand",
                },
                "b": map[string]interface{}{
                    "type":        "number",
                    "description": "Second operand",
                },
            },
            Required: []string{"operation", "a", "b"},
        },
    },
}
```

## Step 2: Implement the Handler

Create a function that handles tool execution:

```go theme={null}
func calculatorHandler(args any) (string, error) {
    // Parse arguments
    argsMap, ok := args.(map[string]interface{})
    if !ok {
        return "", fmt.Errorf("invalid arguments")
    }

    operation, _ := argsMap["operation"].(string)
    a, _ := argsMap["a"].(float64)
    b, _ := argsMap["b"].(float64)

    var result float64
    switch operation {
    case "add":
        result = a + b
    case "subtract":
        result = a - b
    case "multiply":
        result = a * b
    case "divide":
        if b == 0 {
            return "", fmt.Errorf("division by zero")
        }
        result = a / b
    default:
        return "", fmt.Errorf("unknown operation: %s", operation)
    }

    return fmt.Sprintf("%.2f", result), nil
}
```

## Step 3: Register the Tool

Register your tool with Bifrost:

```go theme={null}
import (
    "context"
    bifrost "github.com/maximhq/bifrost/core"
    "github.com/maximhq/bifrost/core/schemas"
)

func main() {
    // Initialize Bifrost with MCP enabled (even empty config is fine)
    client, err := bifrost.Init(context.Background(), schemas.BifrostConfig{
        Account: account,
        MCPConfig: &schemas.MCPConfig{}, // Required for tool registration
    })
    if err != nil {
        panic(err)
    }

    // Register the calculator tool
    err = client.RegisterMCPTool(
        "calculator",
        "Perform basic arithmetic operations",
        calculatorHandler,
        calculatorSchema,
    )
    if err != nil {
        panic(fmt.Sprintf("Failed to register tool: %v", err))
    }

    // Now the tool is available in all chat requests
}
```

## Complete Example

Here's a complete example with multiple tools:
