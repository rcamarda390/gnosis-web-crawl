---
title: "Adding a new provider: Test File Structure"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/adding-a-provider.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Adding a new provider: Test File Structure."
relates_to: ["bifrost-contributing-adding-a-provider", "bifrost-contributing-adding-a-provider-19", "bifrost-contributing-adding-a-provider-21"]
---

# Adding a new provider

> Source: https://docs.getbifrost.ai/contributing/adding-a-provider.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Adding a new provider: Test File Structure.

## Test File Structure

Create `core/providers/[provider_name]/[provider_name]_test.go`:

**Example Test File Structure**:

```go
package providername_test

import (
    "os"
    "testing"

    "github.com/maximhq/bifrost/core/internal/llmtests"
    "github.com/maximhq/bifrost/core/schemas"
)

func TestProviderName(t *testing.T) {
    t.Parallel()

    // Check for API key - skip if not available
    if os.Getenv("PROVIDER_API_KEY") == "" {
        t.Skip("Skipping tests because PROVIDER_API_KEY is not set")
    }

    // Initialize test client
    client, ctx, cancel, err := llmtests.SetupTest()
    if err != nil {
        t.Fatalf("Error initializing test setup: %v", err)
    }
    defer cancel()

    // Configure test scenarios
    testConfig := llmtests.ComprehensiveTestConfig{
        Provider:  schemas.ProviderName,
        ChatModel: "model-name",
        Fallbacks: []schemas.Fallback{
            {Provider: schemas.ProviderName, Model: "fallback-model"},
        },
        Scenarios: llmtests.TestScenarios{
            SimpleChat:            true,
            CompletionStream:      true,
            ToolCalls:             true,
            TextCompletion:        false,  // Not supported
            Embedding:             false,  // Not supported
            ListModels:            true,
            // ... configure based on provider capabilities
        },
    }

    // Run all tests
    t.Run("ProviderNameTests", func(t *testing.T) {
        llmtests.RunAllComprehensiveTests(t, client, ctx, testConfig)
    })

    client.Shutdown()
}
````

***

## Test Configuration Requirements

**Environment Variables**:

* **REQUIRED**: `[PROVIDER_NAME]_API_KEY` - API key for the provider
* **Optional**: `PROVIDER_BASE_URL` - Custom base URL for testing

**Example**:

```bash theme={null}
export CEREBRAS_API_KEY="your-api-key-here"
export HUGGING_FACE_API_KEY="your-hf-token-here"
```

**Package Declaration**:

* Use `package [provider_name]_test` (note the `_test` suffix)
* This ensures tests don't access unexported functions (tests external behavior)

<Tip>See complete test examples in `core/providers/cerebras/cerebras_test.go`, `core/providers/huggingface/huggingface_test.go`, or other existing providers.</Tip>

***

## Test Scenarios Configuration

The `llmtests.TestScenarios` struct defines which tests to run. Set each field based on provider capabilities:

#### Core Test Scenarios

| Scenario | Enable if... |
| - | - |
| `SimpleChat` | Provider supports basic chat completion |
| `CompletionStream` | Provider supports streaming chat |
| `TextCompletion` | Provider supports text completions (legacy) |
| `TextCompletionStream` | Provider supports streaming text completions |
| `ToolCalls` | Provider supports function/tool calling |
| `ToolCallsStreaming` | Provider supports streaming with tool calls |
| `Embedding` | Provider supports text embeddings |
| `ListModels` | Provider has a list models endpoint |
| `ImageURL` | Provider accepts image URLs in messages |
| `ImageBase64` | Provider accepts base64-encoded images |

<Tip>For a complete list of all available test scenarios and their descriptions, check the `llmtests.TestScenarios` struct in `core/internal/llmtests/`.</Tip>

***

## Model Configuration

**ChatModel** (REQUIRED if any chat scenario is enabled):

```go theme={null}
ChatModel: "llama-3.3-70b",    // Primary model for chat tests
```

**TextModel** (REQUIRED if any text completion scenario is enabled):

```go theme={null}
TextModel: "llama3.1-8b",      // Model for text completion tests
```

**EmbeddingModel** (REQUIRED if Embedding scenario is enabled):

```go theme={null}
EmbeddingModel: "text-embedding-ada-002",  // Model for embedding tests
```

**Fallbacks** (OPTIONAL but recommended):

```go theme={null}
Fallbacks: []schemas.Fallback{
    {Provider: schemas.Cerebras, Model: "llama3.1-8b"},
    {Provider: schemas.Cerebras, Model: "gpt-oss-120b"},
},
```

* Fallbacks are tested if primary model fails
* Tests that fallback mechanism works correctly

***
