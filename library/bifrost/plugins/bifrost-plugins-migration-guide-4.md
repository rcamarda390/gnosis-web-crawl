---
title: "Plugin Migration Guide: Accessing Request Method and Path"
category: plugins
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/plugins/migration-guide.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Plugin Migration Guide: Accessing Request Method and Path."
relates_to:
  - by-subject/bifrost/plugins/bifrost-plugins-migration-guide.md
  - by-subject/bifrost/plugins/bifrost-plugins-migration-guide-3.md
  - by-subject/bifrost/plugins/bifrost-plugins-migration-guide-5.md
---

# Plugin Migration Guide

> Source: https://docs.getbifrost.ai/plugins/migration-guide.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Plugin Migration Guide: Accessing Request Method and Path.

## Accessing Request Method and Path

v1.3.x:

```go theme={null}
// url parameter contained the full URL
func TransportInterceptor(ctx *schemas.BifrostContext, url string, headers map[string]string, body map[string]any) (map[string]string, map[string]any, error) {
	// Limited access to URL
	return headers, body, nil
}
```

v1.4.x+:

```go theme={null}
func HTTPTransportPreHook(ctx *schemas.BifrostContext, req *schemas.HTTPRequest) (*schemas.HTTPResponse, error) {
	// Full access to request properties
	method := req.Method        // "GET", "POST", etc.
	path := req.Path            // "/v1/chat/completions"
	query := req.Query          // map[string]string of query params
	pathParams := req.PathParams // map[string]string of path variables (e.g., {model})
	return nil, nil
}

func HTTPTransportPostHook(ctx *schemas.BifrostContext, req *schemas.HTTPRequest, resp *schemas.HTTPResponse) error {
	// Access both request and response
	statusCode := resp.StatusCode
	responseHeaders := resp.Headers
	responseBody := resp.Body
	_ = statusCode      // Use variables...
	_ = responseHeaders
	_ = responseBody
	return nil
}
```

## Testing Your Migration

1. Build your updated plugin:
   ```bash theme={null}
   go build -buildmode=plugin -o my-plugin.so main.go
   ```

2. Update Bifrost to v1.4.x:
   ```bash theme={null}
   go get github.com/maximhq/bifrost/core@v1.4.0
   ```

3. Test with a simple request:
   ```bash theme={null}
   curl -X POST http://localhost:8080/v1/chat/completions \
     -H "Content-Type: application/json" \
     -d '{"model": "openai/gpt-4o-mini", "messages": [{"role": "user", "content": "Hello"}]}'
   ```

4. Verify logs show both hooks being called:
   ```
   HTTPTransportPreHook called
   PreLLMHook called
   PostLLMHook called
   HTTPTransportPostHook called
   ```

## Plugin fails to load after migration

Error: plugin: symbol TransportInterceptor not found

This error occurs if Bifrost v1.4.x is looking for the old function. Make sure:

1. You've updated to HTTPTransportPreHook and HTTPTransportPostHook
2. The function signatures match exactly:
   * func HTTPTransportPreHook(ctx *schemas.BifrostContext, req *schemas.HTTPRequest) (*schemas.HTTPResponse, error)
   * func HTTPTransportPostHook(ctx *schemas.BifrostContext, req *schemas.HTTPRequest, resp *schemas.HTTPResponse) error
3. You've rebuilt the plugin with the correct core version

## Body modification not working

Make sure you're assigning back to req.Body in the pre-hook:

```go theme={null}
// Wrong - body changes lost
var body map[string]any
sonic.Unmarshal(req.Body, &body)
body["model"] = "gpt-4"
// Missing: req.Body = ...

// Correct - body changes applied
var body map[string]any
sonic.Unmarshal(req.Body, &body)
body["model"] = "gpt-4"
req.Body, _ = sonic.Marshal(body)  // Assign back!
```

## Response modification not working

Make sure you're modifying resp in the post-hook:

```go theme={null}
func HTTPTransportPostHook(ctx *schemas.BifrostContext, req *schemas.HTTPRequest, resp *schemas.HTTPResponse) error {
	// Modify response headers
	resp.Headers["x-custom-header"] = "value"

	// Modify response body
	var body map[string]any
	sonic.Unmarshal(resp.Body, &body)
	body["extra_field"] = "value"
	resp.Body, _ = sonic.Marshal(body)

	return nil
}
```

## Headers not being set

Make sure you're modifying req.Headers or resp.Headers directly:

```go theme={null}
// Set request header in pre-hook
req.Headers["x-custom-header"] = "value"

// Set response header in post-hook
resp.Headers["x-custom-header"] = "value"

// Read headers using case-insensitive helper
value := req.CaseInsensitiveHeaderLookup("X-Custom-Header")
```

## Context values not available in post-hook

Make sure you're using the correct context key type:

```go theme={null}
// In pre-hook - set value
ctx.SetValue(schemas.BifrostContextKey("my-key"), "my-value")

// In post-hook - read value
if val := ctx.Value(schemas.BifrostContextKey("my-key")); val != nil {
	// Use val
}
```

## Streaming Chunk Hook (v1.4.x)

Bifrost v1.4.x introduces a new hook for intercepting streaming response chunks:
