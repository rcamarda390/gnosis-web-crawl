---
title: "Adding a new provider: File Conventions & Responsibilities (cont. 5)"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/adding-a-provider.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Adding a new provider: File Conventions & Responsibilities (cont. 5)."
relates_to: ["bifrost-contributing-adding-a-provider", "bifrost-contributing-adding-a-provider-4", "bifrost-contributing-adding-a-provider-6"]
---

# Adding a new provider

> Source: https://docs.getbifrost.ai/contributing/adding-a-provider.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Adding a new provider: File Conventions & Responsibilities (cont. 5).

## File Conventions & Responsibilities (cont. 5)

**Method Implementation Pattern** (STRICT ORDER):

1. **Validation**: Check request validity (optional, usually done in converter)
2. **Convert Request**: Call `To[Provider][Feature]Request()` from feature file
3. **Build HTTP Request**: Construct URL, headers, body
4. **Execute Request**: Use `provider.client.Do()` or streaming logic
5. **Handle Errors**: Parse and convert provider errors to `schemas.BifrostError`
6. **Convert Response**: Call `ToBifrost[Feature]Response()` from feature file
7. **Return Result**: Return Bifrost response or error

**Example Method** (generic pattern):

```go theme={null}
func (p *ProviderNameProvider) ChatCompletion(
    ctx context.Context,
    key schemas.Key,
    request *schemas.BifrostChatRequest,
) (*schemas.BifrostChatResponse, *schemas.BifrostError) {
    // 1. Convert Request
    providerReq := ToProviderNameChatCompletionRequest(request)

    // 2. Build HTTP Request
    body, err := sonic.Marshal(providerReq)
    if err != nil {
        return nil, &schemas.BifrostError{/* ... */}
    }

    req := fasthttp.AcquireRequest()
    defer fasthttp.ReleaseRequest(req)

    req.SetRequestURI(p.networkConfig.BaseURL + "/v1/chat/completions")
    req.Header.SetMethod("POST")
    req.Header.Set("Authorization", "Bearer "+key.Value)
    req.Header.Set("Content-Type", "application/json")
    req.SetBody(body)

    // 3. Execute Request
    resp := fasthttp.AcquireResponse()
    defer fasthttp.ReleaseResponse(resp)

    if err := p.client.Do(req, resp); err != nil {
        return nil, &schemas.BifrostError{/* ... */}
    }

    // 4. Handle Errors
    if resp.StatusCode() != 200 {
        return nil, parseErrorResponse(resp.Body())
    }

    // 5. Convert Response
    var providerResp ProviderNameChatResponse
    if err := sonic.Unmarshal(resp.Body(), &providerResp); err != nil {
        return nil, &schemas.BifrostError{/* ... */}
    }

    return ToBifrostChatResponse(&providerResp)
}
```

***

## File Conventions & Responsibilities (cont. 6)

#### 4. Feature Files (`chat.go`, `embedding.go`, `speech.go`, etc.) (The Converter Layer)

**CRITICAL RULE**: These files contain **pure transformation functions** ONLY. No HTTP calls, no logging, no side effects.

**File Naming Convention**:

* `chat.go` - Chat completion converters
* `embedding.go` - Embedding converters
* `speech.go` - Text-to-speech converters
* `transcription.go` - Speech-to-text converters
* `models.go` - List models converters
* `responses.go` - Response format converters

**Function Naming Convention** (STRICT):

* **To Provider Format**: `To[ProviderName][Feature]Request(bifrostReq *schemas.Bifrost[Feature]Request) *[ProviderName][Feature]Request`
* **To Bifrost Format**: `ToBifrost[Feature]Response(providerResp *[ProviderName][Feature]Response) (*schemas.Bifrost[Feature]Response, *schemas.BifrostError)`

**Examples**:

* `ToHuggingFaceChatCompletionRequest`
* `ToBifrostChatResponse`
* `ToHuggingFaceEmbeddingRequest`
* `ToBifrostEmbeddingResponse`

**Required Converter Pairs** (if feature is supported):

* Request converter: Bifrost → Provider
* Response converter: Provider → Bifrost

**Real Example from `core/providers/huggingface/chat.go`**:
