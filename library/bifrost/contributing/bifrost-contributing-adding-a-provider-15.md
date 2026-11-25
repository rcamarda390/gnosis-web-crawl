---
title: "Adding a new provider: For Non-OpenAI-compatible Providers (cont. 7)"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/adding-a-provider.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Adding a new provider: For Non-OpenAI-compatible Providers (cont. 7)."
relates_to:
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider.md
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider-14.md
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider-16.md
---

# Adding a new provider

> Source: https://docs.getbifrost.ai/contributing/adding-a-provider.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Adding a new provider: For Non-OpenAI-compatible Providers (cont. 7).

## For Non-OpenAI-compatible Providers (cont. 7)

Key conversion patterns to implement:

```go theme={null}
// Request Converter - Maps Bifrost standard to provider format
func To[ProviderName][Feature]Request(bifrostReq) *[ProviderName]Request {
    // 1. Nil check
    // 2. Convert messages/input
    // 3. Map standard parameters (temp, max_tokens, etc.)
    // 4. Map tools/functions if supported
    // 5. Map ExtraParams to provider-specific fields
    return providerReq
}

// Response Converter - Maps provider format back to Bifrost
func ToBifrost[Feature]Response(providerResp) (*schemas.BifrostResponse, *schemas.BifrostError) {
    // 1. Nil check with error return
    // 2. Convert choices/results
    // 3. Convert messages/content
    // 4. Convert tool calls if present
    // 5. Convert usage/metadata
    return bifrostResp, nil
}
```

Converter Checklist for Each Feature File:

* ✅ Request converter: To[ProviderName][Feature]Request
* ✅ Response converter: ToBifrost[Feature]Response
* ✅ Nil checks at start of every function
* ✅ Pre-allocate slices with capacity
* ✅ Handle all optional fields with nil checks
* ✅ Map ExtraParams to provider-specific fields
* ✅ Return errors for response converters
* ✅ Document complex transformations

> [!TIP]
>
> See actual implementation examples in core/providers/huggingface/, core/providers/anthropic/, or other existing providers for complete patterns.

#### Phase 6: Implement Provider (provider\_name.go)

7. Create [provider_name].go - Wire Everything Together:

   See detailed structure in "File Conventions & Responsibilities" section above.

   Implementation Checklist:

   * ✅ Package comment at top
   * ✅ All imports organized (stdlib, external, internal)
   * ✅ Provider struct with correct field order
   * ✅ Response pools (if using sync.Pool)
   * ✅ Constructor with proper initialization
   * ✅ GetProviderKey() method
   * ✅ All interface methods implemented
   * ✅ Each method follows the strict order: convert → execute → handle errors → convert back

## For Non-OpenAI-compatible Providers (cont. 8)

#### Phase 7: Add Tests

8. Create [provider_name]_test.go:

   See "Adding Automated Tests" section below for complete details.

## For OpenAI-compatible Providers

For OpenAI-compatible providers, follow the simpler structure shown in the "OpenAI-compatible Providers" section above.

Implementation Checklist:

* ✅ Create [provider_name].go only
* ✅ Import github.com/maximhq/bifrost/core/providers/openai
* ✅ Implement constructor returning (*Provider, error)
* ✅ Set default BaseURL specific to provider
* ✅ Delegate all methods to openai.HandleOpenAI* functions
* ✅ Return errors for unsupported features
* ✅ Create [provider_name]_test.go

## Adding to UI

Once your provider is implemented and tested, you need to integrate it into the Bifrost UI and CI/CD pipelines.

## Step 1: Update UI Constants

#### a. Add Model Placeholder (ui/lib/constants/config.ts)

Add a model placeholder example for your provider to help users understand the expected model format:

```typescript theme={null}
export const ModelPlaceholders = {
    openai: "e.g. gpt-4, gpt-3.5-turbo",
    anthropic: "e.g. claude-3-opus, claude-3-sonnet",
    // ... other providers
    [providername]: "e.g. model-1, model-2",  // Add your provider here
};
```

Example:

```typescript theme={null}
huggingface: "e.g. google/gemma-2-2b-it, nebius/Qwen/Qwen3-Embedding-8B",
```

#### b. Set Key Requirement (ui/lib/constants/config.ts)

Specify whether your provider requires an API key:

```typescript theme={null}
export const isKeyRequiredByProvider: Record<ProviderName, boolean> = {
    openai: true,
    anthropic: true,
    // ... other providers
    [providername]: true,  // Set to true if API key is required, false otherwise
};
```

Example:

```typescript theme={null}
huggingface: true,  // HuggingFace requires API key
ollama: false,      // Ollama doesn't require API key (local)
```
