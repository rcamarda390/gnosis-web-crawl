---
title: "Adding a new provider: Test Scenarios Configuration"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/adding-a-provider.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Adding a new provider: Test Scenarios Configuration."
relates_to:
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider.md
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider-20.md
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider-22.md
---

# Adding a new provider

> Source: https://docs.getbifrost.ai/contributing/adding-a-provider.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Adding a new provider: Test Scenarios Configuration.

## Test Scenarios Configuration

The llmtests.TestScenarios struct defines which tests to run. Set each field based on provider capabilities:

#### Core Test Scenarios

| Scenario | Enable if... |
| - | - |
| SimpleChat | Provider supports basic chat completion |
| CompletionStream | Provider supports streaming chat |
| TextCompletion | Provider supports text completions (legacy) |
| TextCompletionStream | Provider supports streaming text completions |
| ToolCalls | Provider supports function/tool calling |
| ToolCallsStreaming | Provider supports streaming with tool calls |
| Embedding | Provider supports text embeddings |
| ListModels | Provider has a list models endpoint |
| ImageURL | Provider accepts image URLs in messages |
| ImageBase64 | Provider accepts base64-encoded images |

> [!TIP]
>
> For a complete list of all available test scenarios and their descriptions, check the llmtests.TestScenarios struct in core/internal/llmtests/.

## Model Configuration

ChatModel (REQUIRED if any chat scenario is enabled):

```go theme={null}
ChatModel: "llama-3.3-70b",    // Primary model for chat tests
```

TextModel (REQUIRED if any text completion scenario is enabled):

```go theme={null}
TextModel: "llama3.1-8b",      // Model for text completion tests
```

EmbeddingModel (REQUIRED if Embedding scenario is enabled):

```go theme={null}
EmbeddingModel: "text-embedding-ada-002",  // Model for embedding tests
```

Fallbacks (OPTIONAL but recommended):

```go theme={null}
Fallbacks: []schemas.Fallback{
    {Provider: schemas.Cerebras, Model: "llama3.1-8b"},
    {Provider: schemas.Cerebras, Model: "gpt-oss-120b"},
},
```

* Fallbacks are tested if primary model fails
* Tests that fallback mechanism works correctly

## Running Tests

Run all tests for your provider:

```bash theme={null}
cd core/providers/[provider_name]
go test -v
```

Run with API key:

```bash theme={null}
PROVIDER_API_KEY="your-key" go test -v
```

Run specific test:

```bash theme={null}
go test -v -run TestProviderName
```

Run with timeout (for slow providers):

```bash theme={null}
go test -v -timeout 5m
```

Skip integration tests (if API key not set):

```bash theme={null}
go test -v -short
```

## Test Checklist

Before submitting your provider, ensure:

* ✅ Test file named [provider_name]_test.go
* ✅ Package is [provider_name]_test
* ✅ t.Parallel() called at start
* ✅ API key check with t.Skip() if not available
* ✅ All supported scenarios enabled in config
* ✅ All unsupported scenarios disabled (set to false)
* ✅ Appropriate models specified (ChatModel, TextModel, EmbeddingModel)
* ✅ Fallback models configured (at least 1-2)
* ✅ client.Shutdown() called at end
* ✅ Tests pass locally with valid API key
* ✅ Tests skip gracefully without API key

## Common Test Failures and Solutions

Test hangs indefinitely:

* Solution: Add timeout: go test -v -timeout 2m
* Cause: Provider not responding or network issue

"API key not set" skip message:

* Solution: Export the required environment variable
* Not a failure: Tests correctly skip when credentials unavailable

"Unsupported feature" errors:

* Solution: Set the scenario to false in TestScenarios
* Cause: Test trying to run unsupported feature

"Model not found" errors:

* Solution: Update ChatModel/TextModel to valid model for provider
* Cause: Model name incorrect or not available

Streaming tests fail but non-streaming pass:

* Solution: Check streaming implementation in provider
* Cause: SSE parsing error or incorrect stream handling

Tool calling tests fail:

* Solution: Verify tool/function conversion in chat.go
* Cause: Tool format doesn't match provider's expected structure
