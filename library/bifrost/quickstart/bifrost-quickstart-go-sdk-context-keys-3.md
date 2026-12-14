---
title: "Context Keys: Send Back Raw Request/Response"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/go-sdk/context-keys.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Context Keys: Send Back Raw Request/Response."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-context-keys.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-context-keys-2.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-context-keys-4.md
---

# Context Keys

> Source: https://docs.getbifrost.ai/quickstart/go-sdk/context-keys.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Context Keys: Send Back Raw Request/Response.

## Send Back Raw Request/Response

Include the original request or response bytes in ExtraFields for debugging.

```go theme={null}
bfCtx := schemas.NewBifrostContext(context.Background(), schemas.NoDeadline)
bfCtx.SetValue(schemas.BifrostContextKeySendBackRawRequest, true)
bfCtx.SetValue(schemas.BifrostContextKeySendBackRawResponse, true)

response, _ := client.ChatCompletionRequest(bfCtx, request)
if response.ChatResponse != nil {
    rawReq := response.ChatResponse.ExtraFields.RawRequest
    rawResp := response.ChatResponse.ExtraFields.RawResponse
}
```

## Passthrough Extra Parameters

When enabled, any parameters in ExtraParams are merged directly into the JSON body sent to the provider, bypassing Bifrost's parameter filtering. Useful for provider-specific parameters that Bifrost doesn't natively support.

```go theme={null}
bfCtx := schemas.NewBifrostContext(context.Background(), schemas.NoDeadline)
bfCtx.SetValue(schemas.BifrostContextKeyPassthroughExtraParams, true)

response, err := client.ChatCompletionRequest(bfCtx, &schemas.BifrostChatRequest{
    Provider: schemas.OpenAI,
    Model:    "gpt-4o-mini",
    Input:    messages,
    Params: &schemas.ChatParameters{
        ExtraParams: map[string]interface{}{
            "custom_param": "value",
            "another_param": 123,
            "nested_param": map[string]interface{}{
                "nested_key": "nested_value",
            },
        },
    },
})
```

> [!NOTE]
>
> * This feature only works for JSON requests, not multipart/form-data requests
> * Parameters already handled by Bifrost are not duplicated - they appear in their proper location
> * Nested parameters are merged recursively with existing nested structures

## MCP Context Keys

These keys control MCP tool execution behavior on a per-request basis. Request-level filtering takes priority over client-level configuration.

### Include Clients

Restrict which MCP clients can provide tools for this request. Pass []string{"*"} to include all clients, or an empty slice to exclude all.

```go theme={null}
bfCtx.SetValue(schemas.MCPContextKeyIncludeClients, []string{"github", "filesystem"})
```

### Include Tools

Restrict which tools are available for this request. Use "clientName-toolName" format for individual tools or "clientName-*" as a wildcard for all tools from a client.

```go theme={null}
// Allow only the search tool from the github client
bfCtx.SetValue(schemas.MCPContextKeyIncludeTools, []string{"github-search_repositories"})

// Allow all tools from filesystem client
bfCtx.SetValue(schemas.MCPContextKeyIncludeTools, []string{"filesystem-*"})
```

### MCP Extra Headers

Forward additional headers to MCP servers during tool execution. Only headers present in the MCP client's configured allowlist are forwarded.

```go theme={null}
bfCtx.SetValue(schemas.BifrostContextKeyMCPExtraHeaders, map[string][]string{
    "x-user-id":    {"user-123"},
    "x-session-id": {"session-abc"},
})
```

## Response Metadata Keys

These keys are set by Bifrost and can be read from the context after a request completes. They are particularly useful in plugins and post-hooks.

## Selected Key Information

After Bifrost selects an API key, it stores the selection details in the context.

```go theme={null}
keyID := ctx.Value(schemas.BifrostContextKeySelectedKeyID).(string)
keyName := ctx.Value(schemas.BifrostContextKeySelectedKeyName).(string)
```

## Requested Provider and Model

The provider and model the caller sent, recorded before any PreRequestHook runs. Routing rules, load balancing and session routing rewrite the request itself, so a plugin reads these to report both sides of a rewrite. They are reserved, so a plugin cannot overwrite them.

```go theme={null}
// What the caller sent (provider is empty when the caller sent a bare model)
requestedProvider, _ := ctx.Value(schemas.BifrostContextKeyRequestedProvider).(schemas.ModelProvider)
requestedModel, _ := ctx.Value(schemas.BifrostContextKeyRequestedModel).(string)

// What it was routed to, inside PreLLMHook
_, routedModel, _ := req.GetRequestFields()
```
