---
title: "Adding a new provider: File Conventions & Responsibilities"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/adding-a-provider.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Adding a new provider: File Conventions & Responsibilities."
relates_to: ["bifrost-contributing-adding-a-provider", "bifrost-contributing-adding-a-provider-3"]
---

# Adding a new provider

> Source: https://docs.getbifrost.ai/contributing/adding-a-provider.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Adding a new provider: File Conventions & Responsibilities.

## File Conventions & Responsibilities

We enforce **strict separation of concerns** to keep providers maintainable and consistent. Each file has a specific purpose and must follow these rules.

***

#### 1. `types.go` (The Data Layer)

**CRITICAL RULE**: All provider-specific structs (Request/Response DTOs) **MUST** go here. **NEVER** define types in other files.

**Naming Convention**:

* Prefix ALL types with the provider name in PascalCase: `[ProviderName][StructName]`
* Examples: `HuggingFaceChatRequest`, `HuggingFaceModel`, `HuggingFaceToolCall`

**JSON Tag Requirements**:

* Use `json` tags that **exactly match** the provider's API field names
* Use `omitempty` for optional fields
* Use pointers for nullable fields to distinguish between "not set" and "zero value"

**Organization**:

* Group related types together with comments (e.g., `// # CHAT TYPES`, `// # MODELS TYPES`)
* Define request types before response types
* Keep nested types near their parent types

**Generic Example Structure**:

## File Conventions & Responsibilities (cont. 1)

```go theme={null}
package providername

import "encoding/json"

// # MODELS TYPES

// ProviderNameModel represents a model from the provider's catalog
type ProviderNameModel struct {
    ID          string   `json:"id"`
    Name        string   `json:"name"`
    Description *string  `json:"description,omitempty"`
    CreatedAt   string   `json:"created_at"`
}

// # CHAT TYPES

// ProviderNameChatRequest represents the request payload for chat completion
type ProviderNameChatRequest struct {
    Model       string                      `json:"model" validate:"required"`
    Messages    []ProviderNameChatMessage   `json:"messages"`
    MaxTokens   *int                        `json:"max_tokens,omitempty"`
    Temperature *float64                    `json:"temperature,omitempty"`
    TopP        *float64                    `json:"top_p,omitempty"`
    Stream      *bool                       `json:"stream,omitempty"`
    Tools       []ProviderNameTool          `json:"tools,omitempty"`
    ToolChoice  json.RawMessage             `json:"tool_choice,omitempty"` // flexible: enum or object
}

// ProviderNameChatMessage represents a single message in a chat
type ProviderNameChatMessage struct {
    Role       *string         `json:"role,omitempty"`
    Content    json.RawMessage `json:"content,omitempty"` // flexible: string or []content items
    Name       *string         `json:"name,omitempty"`
    ToolCalls  []ProviderNameToolCall `json:"tool_calls,omitempty"`
}
```

**Key Points**:

* Use `json.RawMessage` for fields that can be multiple types (string or object/array)
* Use pointers (`*float64`, `*bool`) for optional fields
* Add validation tags when appropriate (`validate:"required"`)
* Include comments for complex or non-obvious types

***

#### 2. `utils.go` (The Helper Layer)

**CRITICAL RULE**: All shared utility functions, constants, and configuration helpers **MUST** go here.

**Constants Naming Convention**:
