---
title: "Tool Hosting: Complete Example (cont. 2)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/tool-hosting.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Tool Hosting: Complete Example (cont. 2)."
relates_to: ["bifrost-mcp-tool-hosting", "bifrost-mcp-tool-hosting-2", "bifrost-mcp-tool-hosting-4"]
---

# Tool Hosting

> Source: https://docs.getbifrost.ai/mcp/tool-hosting.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Tool Hosting: Complete Example (cont. 2).

## Complete Example (cont. 2)

***

## Typed Handlers

For better type safety, use typed structs with JSON marshaling:

```go theme={null}
// Define typed arguments
type WeatherArgs struct {
    City    string `json:"city"`
    Units   string `json:"units,omitempty"` // celsius or fahrenheit
}

type WeatherResponse struct {
    City        string  `json:"city"`
    Temperature float64 `json:"temperature"`
    Units       string  `json:"units"`
    Condition   string  `json:"condition"`
}

func weatherHandler(args any) (string, error) {
    // Parse to typed struct
    argsBytes, _ := json.Marshal(args)
    var typedArgs WeatherArgs
    if err := json.Unmarshal(argsBytes, &typedArgs); err != nil {
        return "", fmt.Errorf("invalid arguments: %v", err)
    }

    // Default units
    if typedArgs.Units == "" {
        typedArgs.Units = "celsius"
    }

    // Your weather logic here...
    response := WeatherResponse{
        City:        typedArgs.City,
        Temperature: 22.5,
        Units:       typedArgs.Units,
        Condition:   "sunny",
    }

    // Return as JSON string
    result, _ := json.Marshal(response)
    return string(result), nil
}
```

***

## Tool Naming

Tool names from `RegisterMCPTool` are prefixed with `bifrostInternal_` when exposed to LLMs:

| Registered Name | LLM Sees |
| - | - |
| `calculator` | `bifrostInternal_calculator` |
| `get_weather` | `bifrostInternal_get_weather` |

This prevents naming conflicts with tools from external MCP servers.

***

## Error Handling

Return errors from your handler to indicate tool execution failures:

```go theme={null}
func myHandler(args any) (string, error) {
    // Validation errors
    if args == nil {
        return "", fmt.Errorf("arguments required")
    }

    // Business logic errors
    if someCondition {
        return "", fmt.Errorf("operation not permitted: %s", reason)
    }

    // External service errors
    result, err := callExternalService()
    if err != nil {
        return "", fmt.Errorf("service error: %w", err)
    }

    return result, nil
}
```

Errors are returned to the LLM as tool error messages, allowing it to handle the failure gracefully.

***

## Accessing Application State

Since tools run in-process, they can access your application's state:

```go theme={null}
type AppContext struct {
    DB        *sql.DB
    Cache     *redis.Client
    UserID    string
    SessionID string
}

func createUserTool(appCtx *AppContext) func(args any) (string, error) {
    return func(args any) (string, error) {
        // Access database
        rows, err := appCtx.DB.Query("SELECT * FROM users WHERE id = ?", appCtx.UserID)
        if err != nil {
            return "", err
        }
        defer rows.Close()

        // Access cache
        cached, _ := appCtx.Cache.Get(context.Background(), "user:"+appCtx.UserID).Result()

        // Return result
        return fmt.Sprintf("User data: %s", cached), nil
    }
}

// Usage
appCtx := &AppContext{
    DB:     db,
    Cache:  redisClient,
    UserID: "user123",
}
client.RegisterMCPTool("get_user_data", "Get current user data", createUserTool(appCtx), schema)
```

***
