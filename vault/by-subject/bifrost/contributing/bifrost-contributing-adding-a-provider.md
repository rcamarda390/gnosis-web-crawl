---
title: "Adding a new provider"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/adding-a-provider.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Adding a new provider."
relates_to: ["bifrost-contributing-adding-a-provider-2"]
---

# Adding a new provider

> Source: https://docs.getbifrost.ai/contributing/adding-a-provider.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Adding a new provider.

> Learn how to contribute a new provider to Bifrost.

This guide will walk you through creating a provider for Bifrost, testing locally, adding it to frontend and CI/CD.

<Note>
  **Quick Reference**: This guide uses simplified generic examples for clarity. For complete, production-ready implementations:

  * **OpenAI-compatible providers**: See `core/providers/cerebras/` or `core/providers/groq/`
  * **Custom API providers**: See `core/providers/huggingface/` or `core/providers/anthropic/`
</Note>

## Setup

1. **Fork and Clone**:
   * Fork the repository: [https://github.com/maximhq/bifrost/](https://github.com/maximhq/bifrost/)
   * Clone your fork: `git clone https://github.com/<your_github_username>/bifrost/`
2. **Initialize**:
   * Run `make dev` at the root of the project to set up dependencies and tools.

## Provider Structure

Bifrost acts as a gateway:

1. Receives a request in a standard format (defined in `core/schemas/`).
2. Converts it to the provider-specific format.
3. Sends the request to the provider's API.
4. Receives the provider's response.
5. Converts it back to the standard Bifrost response format.

To implement a new provider, first step is to add the provider name in `core/schemas/bifrost.go`

* Add it in const declaration of `ModelProvider` type in the format `[ProviderName] ModelProvider = "[providername]"`
* Then, add it in the StandardProviders array in the same file and if needed add in SupportedBaseProviders.

Next, you will create a directory in `core/providers/` and populate it with specific files following our strict conventions.

## Directory Structure

The directory structure differs based on whether the provider is OpenAI API compatible:

#### Non-OpenAI-compatible Providers

If the provider has a **custom API format** (not OpenAI-compatible), create a new folder `core/providers/[provider_name]/`.

**Complete Reference Structure** (see `core/providers/huggingface/`):

```text theme={null}
core/providers/
└─ [provider_name]/                 # e.g., huggingface/
    ├── [provider_name].go          # Main provider implementation (REQUIRED)
    ├── [provider_name]_test.go     # Provider automated tests (REQUIRED)
    ├── types.go                    # ALL provider-specific types/structs (REQUIRED)
    ├── utils.go                    # ALL utility functions and constants (REQUIRED)
    ├── errors.go                   # Error handling (if supported)
    ├── chat.go                     # Converters for Chat Completion (if supported)
    ├── speech.go                   # Converters for Text-to-Speech (if supported)
    ├── transcription.go            # Converters for Speech-to-Text (if supported)
    ├── embedding.go                # Converters for Embeddings (if supported)
    ├── images.go                   # Converters for Images (if supported)
    ├── batches.go                  # Converters for Batches (if supported)
    ├── files.go                    # Converters for Files (if supported)
    ├── models.go                   # Converters for List Models (if supported)
    └── responses.go                # Converters for Response Models (if supported)
```

**File Creation Order (CRITICAL)**:

1. Create `types.go` FIRST - Define all provider-specific request/response structures
2. Create `utils.go` SECOND - Define constants, base URLs, and helper functions
3. Create feature files (`chat.go`, `embedding.go`, etc.) THIRD - Implement converters
4. Create `[provider_name].go` FOURTH - Wire everything together
5. Create `[provider_name]_test.go` LAST - Add comprehensive tests

#### OpenAI-compatible Providers

## Directory Structure (cont. 1)

If the provider is **OpenAI API compatible**, you only need a minimal structure:

**Minimal Reference Structure** (see `core/providers/cerebras/`):

```text theme={null}
core/providers/
└─ [provider_name]/                 # e.g., cerebras/
    ├── [provider_name].go          # Main provider implementation (REQUIRED)
    └── [provider_name]_test.go     # Provider automated tests (REQUIRED)
```

These providers reuse the OpenAI converter logic from `core/providers/openai/`.
