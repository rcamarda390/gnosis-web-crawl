---
title: "Adding a new provider: File Conventions & Responsibilities (cont. 8)"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/adding-a-provider.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Adding a new provider: File Conventions & Responsibilities (cont. 8)."
relates_to:
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider.md
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider-6.md
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider-8.md
---

# Adding a new provider

> Source: https://docs.getbifrost.ai/contributing/adding-a-provider.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Adding a new provider: File Conventions & Responsibilities (cont. 8).

## File Conventions & Responsibilities (cont. 8)

Generic Example - Embedding Converter:

```go theme={null}
package providername

import (
    "github.com/maximhq/bifrost/core/schemas"
)

// ToProviderNameEmbeddingRequest converts a Bifrost embedding request to provider format
func ToProviderNameEmbeddingRequest(bifrostReq *schemas.BifrostEmbeddingRequest) *ProviderNameEmbeddingRequest {
    if bifrostReq == nil {
        return nil
    }

    providerReq := &ProviderNameEmbeddingRequest{
        Model: bifrostReq.Model,
    }

    // Convert input
    if bifrostReq.Input != nil {
        if bifrostReq.Input.Text != nil {
            providerReq.Input = *bifrostReq.Input.Text
        } else if bifrostReq.Input.Texts != nil {
            providerReq.Input = bifrostReq.Input.Texts
        }
    }

    // Map provider-specific parameters from ExtraParams
    if bifrostReq.Params != nil && bifrostReq.Params.ExtraParams != nil {
        if normalize, ok := bifrostReq.Params.ExtraParams["normalize"].(bool); ok {
            providerReq.Normalize = &normalize
        }
    }

    return providerReq
}
```

Generic Example - List Models Converter:

## File Conventions & Responsibilities (cont. 9)

```go theme={null}
package providername

import (
    "strings"
    schemas "github.com/maximhq/bifrost/core/schemas"
)

// ToBifrostListModelsResponse converts provider models list to Bifrost format
func ToBifrostListModelsResponse(
    providerResp *ProviderNameListModelsResponse,
    providerKey schemas.ModelProvider,
) *schemas.BifrostListModelsResponse {
    if providerResp == nil {
        return nil
    }

    bifrostResponse := &schemas.BifrostListModelsResponse{
        Data: make([]schemas.Model, 0, len(providerResp.Models)),
    }

    for _, model := range providerResp.Models {
        // Determine supported methods based on model capabilities
        supported := determineSupportedMethods(model)
        if len(supported) == 0 {
            continue
        }

        newModel := schemas.Model{
            ID:               model.ID,
            Name:             &model.Name,
            SupportedMethods: supported,
        }

        bifrostResponse.Data = append(bifrostResponse.Data, newModel)
    }

    return bifrostResponse
}

// Helper to determine which Bifrost methods a model supports
func determineSupportedMethods(model ProviderNameModel) []string {
    methods := []string{}

    // Logic to derive supported methods from model metadata
    // This varies by provider

    return methods
}
```

Converter Best Practices:

1. Always check for nil inputs at the start
2. Pre-allocate slices with known capacity for performance
3. Handle optional fields using pointers in types
4. Use ExtraParams for provider-specific fields not in standard schema
5. Document complex conversions with inline comments
6. Keep functions pure - no side effects, no external state
7. Return errors when conversion fails (for response converters)

## OpenAI-compatible Providers

If you are implementing a provider that is strictly OpenAI API compatible, the implementation is significantly simpler. You reuse all the conversion logic from core/providers/openai/.

When to Use This Approach:

* Provider's API is 100% OpenAI-compatible
* Same request/response formats
* Same endpoint paths (/v1/chat/completions, /v1/completions, etc.)
* Only differences are: base URL, authentication, and possibly some extra headers

Complete Reference: core/providers/cerebras/cerebras.go

#### Step 1: Create the Provider File

Create core/providers/[provider_name]/[provider_name].go:
