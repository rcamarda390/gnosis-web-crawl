---
title: "JSON Parser: Real-Life Streaming Example (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/plugins/jsonparser.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use JSON Parser: Real-Life Streaming Example (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-plugins-jsonparser.md
  - by-subject/bifrost/features/bifrost-features-plugins-jsonparser-2.md
  - by-subject/bifrost/features/bifrost-features-plugins-jsonparser-4.md
---

# JSON Parser

> Source: https://docs.getbifrost.ai/features/plugins/jsonparser.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use JSON Parser: Real-Life Streaming Example (cont. 1).

## Real-Life Streaming Example (cont. 1)

```go theme={null}
package main

import (
    "context"
    "encoding/json"
    "fmt"
    "time"
    "github.com/maximhq/bifrost/core"
    "github.com/maximhq/bifrost/core/schemas"
    "github.com/maximhq/bifrost/plugins/jsonparser"
)

func main() {
    // Create JSON parser plugin
    jsonPlugin := jsonparser.NewJsonParserPlugin(jsonparser.PluginConfig{
        Usage:           jsonparser.AllRequests,
        CleanupInterval: 2 * time.Minute,
        MaxAge:          10 * time.Minute,
    })

    // Initialize Bifrost with the plugin
    client, err := bifrost.Init(context.Background(), schemas.BifrostConfig{
        Account: &MyAccount{},
        LLMPlugins: []schemas.LLMPlugin{jsonPlugin},
    })
    if err != nil {
        panic(err)
    }
    defer client.Shutdown()

    // Request structured JSON response
    request := &schemas.BifrostChatRequest{
        Provider: schemas.OpenAI,
        Model:    "gpt-4o-mini",
        Input: []schemas.ChatMessage{
            {
                Role: schemas.ChatMessageRoleUser,
                Content: schemas.ChatMessageContent{
                    ContentStr: bifrost.Ptr("Return user profile as JSON: {\"name\": \"John Doe\", \"email\": \"john@example.com\"}"),
                },
            },
        },
    }

    // Stream the response
    stream, bifrostErr := client.ChatCompletionStreamRequest(schemas.NewBifrostContext(context.Background(), schemas.NoDeadline), request)
    if bifrostErr != nil {
        panic(bifrostErr)
    }

    fmt.Println("Streaming JSON response:")
    for chunk := range stream {
        if chunk.BifrostChatResponse != nil && len(chunk.BifrostChatResponse.Choices) > 0 {
            choice := chunk.BifrostChatResponse.Choices[0]
            if choice.ChatStreamResponseChoice != nil && choice.ChatStreamResponseChoice.Delta != nil {
                content := *choice.ChatStreamResponseChoice.Delta.Content
                fmt.Printf("Chunk: %s\n", content)

                // With JSON parser, you can parse each chunk immediately
                var jsonData map[string]interface{}
                if err := json.Unmarshal([]byte(content), &jsonData); err == nil {
                    fmt.Printf("✅ Valid JSON parsed successfully\n")
                } else {
                    fmt.Printf("❌ Invalid JSON: %v\n", err)
                }
            }
        }
    }
}
```

## Real-Life Streaming Example (cont. 2)

Without JSON Parser (raw streaming chunks):

```
Chunk 1: `{`                    ❌ Invalid JSON
Chunk 2: `{"name"`              ❌ Invalid JSON
Chunk 3: `{"name": "John"`      ❌ Invalid JSON
Chunk 4: `{"name": "John Doe"`  ❌ Invalid JSON
```

With JSON Parser (processed chunks):

```
Chunk 1: `{}`                               ✅ Valid JSON
Chunk 2: `{"name": ""}`                     ✅ Valid JSON
Chunk 3: `{"name": "John"}`                 ✅ Valid JSON
Chunk 4: `{"name": "John Doe"}`             ✅ Valid JSON
```

## Use Cases

* Function Calling: Stream tool call arguments as valid JSON throughout the response
* Structured Data: Stream complex JSON objects (user profiles, product catalogs) progressively
* Real-time Parsing: Enable client-side JSON parsing at each streaming step without waiting for completion
* API Integration: Forward streaming JSON to downstream services that expect valid JSON
* Live Updates: Update UI components with valid JSON data as it streams in

## Example Transformations

| Input | Output |
| - | - |
| {"name": "John" | {"name": "John"} |
| ["apple", "banana" | ["apple", "banana"] |
| {"user": {"name": "John" | {"user": {"name": "John"}} |
| {"message": "Hello\nWorld" | {"message": "Hello\nWorld"} |
| "" (empty string) | {} |
| "   " (whitespace only) | {} |
