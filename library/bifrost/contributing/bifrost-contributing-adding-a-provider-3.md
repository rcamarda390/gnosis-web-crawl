---
title: "Adding a new provider: File Conventions & Responsibilities (cont. 2)"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/adding-a-provider.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Adding a new provider: File Conventions & Responsibilities (cont. 2)."
relates_to:
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider.md
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider-2.md
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider-4.md
---

# Adding a new provider

> Source: https://docs.getbifrost.ai/contributing/adding-a-provider.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Adding a new provider: File Conventions & Responsibilities (cont. 2).

## File Conventions & Responsibilities (cont. 2)

* Use camelCase for unexported constants: defaultInferenceBaseURL
* Use SCREAMING\_SNAKE\_CASE for exported constants: INFERENCE_PROVIDERS
* Group related constants together

Function Naming Convention:

* Use camelCase for unexported helpers: convertTypeToLowerCase, parseErrorResponse
* Use PascalCase for exported utilities: ConfigureProxy, BuildHeaders

Required Contents:

1. Base URLs and API endpoints
2. Default values and limits
3. Provider-specific constants (like model names, inference providers)
4. HTTP request helpers (headers, authentication)
5. Error handling utilities
6. Data transformation helpers

Generic Example Structure:

```go theme={null}
package providername

import (
    "context"
    "strings"
    "time"

    providerUtils "github.com/maximhq/bifrost/core/providers/utils"
    schemas "github.com/maximhq/bifrost/core/schemas"
    "github.com/valyala/fasthttp"
)

const (
    defaultBaseURL = "https://api.provider.com"
)

const (
    defaultLimit = 100
    maxLimit     = 500
)

// Helper to parse provider-specific model format
func parseModelString(model string) (string, string) {
    parts := strings.Split(model, "/")
    if len(parts) == 2 {
        return parts[0], parts[1]
    }
    return "", model
}

// Helper to convert type fields to lowercase in JSON schemas
func convertTypeToLowerCase(schema map[string]interface{}) {
    // Implementation for schema normalization...
}
```

Organization Tips:

* Group constants by category (URLs, limits, enums)
* Document the source/reason for constants (API docs, limits)
* Keep helper functions focused and single-purpose
* Include error handling in utility functions

#### 3. [provider_name].go (The Controller Layer)

CRITICAL RULE: This is the orchestration layer. It coordinates the request flow but delegates all conversion logic to feature files.

Naming Convention:

## File Conventions & Responsibilities (cont. 3)

* Provider struct: [ProviderName]Provider (e.g., HuggingFaceProvider)
* Constructor: New[ProviderName]Provider(config *schemas.ProviderConfig, logger schemas.Logger)
* Methods: Match interface exactly: ChatCompletion, ChatCompletionStream, ListModels, etc.

Required Struct Fields (in order):

```go theme={null}
type [ProviderName]Provider struct {
    logger               schemas.Logger              // ALWAYS first
    client               *fasthttp.Client            // HTTP client
    networkConfig        schemas.NetworkConfig       // Network settings
    sendBackRawResponse  bool                        // Debug flag
    customProviderConfig *schemas.CustomProviderConfig // Optional
}
```

Constructor Requirements:

1. Accept *schemas.ProviderConfig and schemas.Logger
2. Call config.CheckAndSetDefaults()
3. Initialize fasthttp.Client with timeouts and limits
4. Configure proxy using providerUtils.ConfigureProxy
5. Set default BaseURL if not provided
6. Trim trailing slashes from BaseURL
7. Pre-warm response pools if using sync.Pool
8. Return provider instance (and error for OpenAI-compatible providers)

Generic Example Structure:
