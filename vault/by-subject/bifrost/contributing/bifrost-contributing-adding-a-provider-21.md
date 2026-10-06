---
title: "Adding a new provider: Running Tests"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/adding-a-provider.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Adding a new provider: Running Tests."
relates_to: ["bifrost-contributing-adding-a-provider", "bifrost-contributing-adding-a-provider-20", "bifrost-contributing-adding-a-provider-22"]
---

# Adding a new provider

> Source: https://docs.getbifrost.ai/contributing/adding-a-provider.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Adding a new provider: Running Tests.

## Running Tests

**Run all tests for your provider**:

```bash theme={null}
cd core/providers/[provider_name]
go test -v
```

**Run with API key**:

```bash theme={null}
PROVIDER_API_KEY="your-key" go test -v
```

**Run specific test**:

```bash theme={null}
go test -v -run TestProviderName
```

**Run with timeout** (for slow providers):

```bash theme={null}
go test -v -timeout 5m
```

**Skip integration tests** (if API key not set):

```bash theme={null}
go test -v -short
```

***

## Test Checklist

Before submitting your provider, ensure:

* ✅ Test file named `[provider_name]_test.go`
* ✅ Package is `[provider_name]_test`
* ✅ `t.Parallel()` called at start
* ✅ API key check with `t.Skip()` if not available
* ✅ All supported scenarios enabled in config
* ✅ All unsupported scenarios disabled (set to `false`)
* ✅ Appropriate models specified (ChatModel, TextModel, EmbeddingModel)
* ✅ Fallback models configured (at least 1-2)
* ✅ `client.Shutdown()` called at end
* ✅ Tests pass locally with valid API key
* ✅ Tests skip gracefully without API key

***

## Common Test Failures and Solutions

**Test hangs indefinitely**:

* **Solution**: Add timeout: `go test -v -timeout 2m`
* **Cause**: Provider not responding or network issue

**"API key not set" skip message**:

* **Solution**: Export the required environment variable
* **Not a failure**: Tests correctly skip when credentials unavailable

**"Unsupported feature" errors**:

* **Solution**: Set the scenario to `false` in `TestScenarios`
* **Cause**: Test trying to run unsupported feature

**"Model not found" errors**:

* **Solution**: Update ChatModel/TextModel to valid model for provider
* **Cause**: Model name incorrect or not available

**Streaming tests fail but non-streaming pass**:

* **Solution**: Check streaming implementation in provider
* **Cause**: SSE parsing error or incorrect stream handling

**Tool calling tests fail**:

* **Solution**: Verify tool/function conversion in `chat.go`
* **Cause**: Tool format doesn't match provider's expected structure

***

## CI/CD Integration

After your tests pass locally, ensure they'll run in the CI/CD pipeline:

#### GitHub Actions Setup

**Required Secret**:
Your provider's API key must be added to GitHub repository secrets by a maintainer:

* Secret name: `PROVIDER_NAME_API_KEY` (uppercase, underscores)
* Example: `HUGGING_FACE_API_KEY`, `CEREBRAS_API_KEY`

**Workflow Files**:
The API key environment variable should already be added if you followed Step 8 in "Adding to UI". Verify it's present in:

* `.github/workflows/pr-tests.yml`
* `.github/workflows/release-pipeline.yml` (4 jobs)

**Test Execution**:
Tests will automatically run on:

* Pull requests (PR tests workflow)
* Release builds (release pipeline workflow)
* Manual workflow triggers

**Skipping Tests**:
If the API key secret is not set, your tests will be skipped (not fail) thanks to the `t.Skip()` check in your test file.

***
