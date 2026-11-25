---
title: "Adding a new provider: For Non-OpenAI-compatible Providers (cont. 1)"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/adding-a-provider.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Adding a new provider: For Non-OpenAI-compatible Providers (cont. 1)."
relates_to:
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider.md
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider-11.md
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider-13.md
---

# Adding a new provider

> Source: https://docs.getbifrost.ai/contributing/adding-a-provider.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Adding a new provider: For Non-OpenAI-compatible Providers (cont. 1).

## For Non-OpenAI-compatible Providers (cont. 1)

   ```go theme={null}
   package [provider_name]

   import "encoding/json"

   // # MODELS TYPES
   // Define model-related types first
   type [ProviderName]Model struct { ... }
   type [ProviderName]ListModelsResponse struct { ... }

   // # CHAT TYPES
   // Define chat-related types
   type [ProviderName]ChatRequest struct { ... }
   type [ProviderName]ChatResponse struct { ... }
   type [ProviderName]ChatMessage struct { ... }
   type [ProviderName]ChatChoice struct { ... }

   // # EMBEDDING TYPES
   // Define embedding-related types
   type [ProviderName]EmbeddingRequest struct { ... }
   type [ProviderName]EmbeddingResponse struct { ... }

   // # SPEECH TYPES (if applicable)
   // Define speech-related types

   // # TRANSCRIPTION TYPES (if applicable)
   // Define transcription-related types

   // # ERROR TYPES
   // Define error response types
   type [ProviderName]ErrorResponse struct { ... }
   ```

   Type Naming Checklist:

   * ✅ All types prefixed with provider name: HuggingFaceChatRequest
   * ✅ JSON tags match provider API exactly: json:"model_name"
   * ✅ Optional fields use omitempty: json:"temperature,omitempty"
   * ✅ Nullable fields use pointers: *float64, *string
   * ✅ Flexible fields use json.RawMessage: Content json.RawMessage
   * ✅ Required fields have validation tags: validate:"required"

#### Phase 4: Define Utilities (utils.go)

5. Create utils.go - Define Constants and Helper Functions:

   Order of Definitions:

## For Non-OpenAI-compatible Providers (cont. 2)

   ```go theme={null}
   package [provider_name]

   import (
       "context"
       "encoding/json"
       "fmt"

       providerUtils "github.com/maximhq/bifrost/core/providers/utils"
       schemas "github.com/maximhq/bifrost/core/schemas"
       "github.com/valyala/fasthttp"
   )

   // 1. BASE URLs (ALWAYS FIRST)
   const (
       defaultBaseURL = "https://api.provider.com"
       alternateURL   = "https://alternate.provider.com"
   )

   // 2. DEFAULT VALUES AND LIMITS
   const (
       defaultTimeout      = 60
       maxRequestSize      = 1024 * 1024 * 10 // 10MB
       defaultModelLimit   = 100
       maxConcurrentCalls  = 5000
   )

   // 3. PROVIDER-SPECIFIC ENUMS/CONSTANTS
   const (
       providerVersion = "v1"
       apiVersion      = "2024-01"
   )

   // 4. CUSTOM TYPES FOR CONSTANTS (if needed)
   type inferenceProvider string

   const (
       providerA inferenceProvider = "provider-a"
       providerB inferenceProvider = "provider-b"
   )

   // 5. HELPER FUNCTIONS
   // Function to build authentication headers
   func buildAuthHeaders(apiKey string) map[string]string { ... }

   // Function to parse error responses
   func parseErrorResponse(body []byte) *schemas.BifrostError { ... }

   // Function to validate model names
   func validateModelName(model string) error { ... }

   // Function to split composite model identifiers
   func splitModelProvider(model string) (provider, modelName string) { ... }
   ```

   Utility Function Checklist:

   * ✅ All base URLs defined as constants
   * ✅ Helper functions use camelCase (unexported) or PascalCase (exported)
   * ✅ Error handling utilities included
   * ✅ HTTP header builders included
   * ✅ Constants grouped logically with comments

#### Phase 5: Implement Converters (Feature Files)

6. Create Feature Files in Order of Complexity (simplest first):

   a. Create models.go (if supported):
