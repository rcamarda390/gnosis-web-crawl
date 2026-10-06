---
title: "Adding a new provider: OpenAI-compatible Providers (cont. 6)"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/adding-a-provider.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Adding a new provider: OpenAI-compatible Providers (cont. 6)."
relates_to: ["bifrost-contributing-adding-a-provider", "bifrost-contributing-adding-a-provider-10", "bifrost-contributing-adding-a-provider-12"]
---

# Adding a new provider

> Source: https://docs.getbifrost.ai/contributing/adding-a-provider.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Adding a new provider: OpenAI-compatible Providers (cont. 6).

## OpenAI-compatible Providers (cont. 6)

***

#### Key Points for OpenAI-compatible Providers

**Constructor Differences**:

* Returns `(*[ProviderName]Provider, error)` instead of just `*[ProviderName]Provider`
* Must set a default `BaseURL` specific to the provider
* Must trim trailing slashes from `BaseURL`

**URL Construction**:

* Use `provider.networkConfig.BaseURL + "/v1/[endpoint]"` for direct paths
* Use `providerUtils.GetPathFromContext(ctx, "/v1/[endpoint]")` when path might be overridden in context

**Authentication Headers**:

* Create `authHeader map[string]string` with `Authorization: Bearer {key}`
* Pass to OpenAI handlers separately from `ExtraHeaders`

**Custom Stream Parsers**:

* Pass `nil` for `customStreamParser` if using standard OpenAI SSE format
* Only implement custom parser if provider uses non-standard streaming format

**Error Handling**:

* OpenAI handlers return `*schemas.BifrostError` - propagate directly
* For unsupported features, return custom error with `StatusNotImplemented`

**Advantages of This Approach**:

* **Automatic updates** - benefits from OpenAI handler improvements
* **Consistent behavior** - same conversion logic as OpenAI
* **Easy maintenance** - only provider-specific config in your file

## Implementation Steps

Follow this **exact order** when implementing a new provider.

***

## For Non-OpenAI-compatible Providers

#### Phase 1: Research & Planning (Before Writing Code)

1. **Study the Provider's API Documentation**:
   * Identify all supported endpoints (chat, embeddings, speech, etc.)
   * Note authentication method (API key, bearer token, custom headers)
   * Document base URL and endpoint paths
   * List all request/response fields
   * Identify provider-specific parameters not in OpenAI schema

2. **Create a Mapping Document** (recommended):
   ```markdown theme={null}
   # Provider: [ProviderName]

   ## Authentication
   - Method: Bearer token / API key in header
   - Header name: Authorization / X-API-Key

   ## Base URL
   - Production: https://api.provider.com
   - Staging: https://staging.provider.com (if applicable)

   ## Endpoints
   - Chat Completions: POST /v1/chat/completions
   - Embeddings: POST /v1/embeddings
   - Models: GET /v1/models

   ## Request Fields
   ### Chat Completions
   - model (required): string
   - messages (required): array
   - temperature (optional): float
   - max_tokens (optional): int
   - [provider_specific_field] (optional): type

   ## Response Fields
   ### Chat Completions
   - id: string
   - choices: array
   - usage: object
   - [provider_specific_field]: type
   ```

***

#### Phase 2: Create Directory Structure

3. **Create Provider Directory**:
   ```bash theme={null}
   mkdir -p core/providers/[provider_name]
   cd core/providers/[provider_name]
   ```

***

#### Phase 3: Define Types (types.go)

4. **Create `types.go` - Define ALL Provider-Specific Types**:

   **Order of Type Definitions**:
