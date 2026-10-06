---
title: "Adding a new provider: Step 7: Register Provider in Core (`core/bifrost.go`)"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/adding-a-provider.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Adding a new provider: Step 7: Register Provider in Core (`core/bifrost.go`)."
relates_to: ["bifrost-contributing-adding-a-provider", "bifrost-contributing-adding-a-provider-16", "bifrost-contributing-adding-a-provider-18"]
---

# Adding a new provider

> Source: https://docs.getbifrost.ai/contributing/adding-a-provider.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Adding a new provider: Step 7: Register Provider in Core (`core/bifrost.go`).

## Step 7: Register Provider in Core (`core/bifrost.go`)

#### a. Add Provider Import

```go theme={null}
import (
    // ... existing imports
    "github.com/maximhq/bifrost/core/providers/[providername]"
)
```

#### b. Add Case to createBaseProvider

```go theme={null}
func (bifrost *Bifrost) createBaseProvider(providerKey schemas.ModelProvider, config *schemas.ProviderConfig) (schemas.Provider, error) {
    // ... existing cases

    case schemas.ProviderName:
        return providername.NewProviderNameProvider(config, bifrost.logger), nil

    default:
        return nil, fmt.Errorf("unsupported provider: %s", targetProviderKey)
}
```

**For OpenAI-compatible providers** (returns error):

```go theme={null}
case schemas.ProviderName:
    return providername.NewProviderNameProvider(config, bifrost.logger)
```

**For non-OpenAI-compatible providers** (no error):

```go theme={null}
case schemas.ProviderName:
    return providername.NewProviderNameProvider(config, bifrost.logger), nil
```

***

## Step 8: Add CI/CD Environment Variables

Add your provider's API key to all GitHub Actions workflow files that run tests.

#### Files to Update:

1. **`.github/workflows/pr-tests.yml`**
2. **`.github/workflows/release-pipeline.yml`** (multiple jobs)

#### Changes Required:

Add the environment variable to the `env:` section:

```yaml theme={null}
env:
    OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
    ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
    # ... other API keys
    PROVIDER_NAME_API_KEY: ${{ secrets.PROVIDER_NAME_API_KEY }}
```

**Example from pr-tests.yml**:

```yaml theme={null}
env:
    OPENAI_API_KEY: ${{ secrets.OPENAI_API_KEY }}
    ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
    AZURE_OPENAI_API_KEY: ${{ secrets.AZURE_OPENAI_API_KEY }}
    HUGGING_FACE_API_KEY: ${{ secrets.HUGGING_FACE_API_KEY }}
```

**Locations in release-pipeline.yml**:

* `core-release` job
* `framework-release` job
* `plugins-release` job
* `bifrost-http-release` job

**Note**: Repository maintainers need to add the actual secret value in GitHub repository settings under `Settings > Secrets and variables > Actions`.

***

## UI Integration Checklist

Before submitting your PR, verify all UI changes:

* ✅ Model placeholder added to `ui/lib/constants/config.ts`
* ✅ Key requirement set in `ui/lib/constants/config.ts`
* ✅ Provider icon added to `ui/lib/constants/icons.tsx`
* ✅ Provider name added to `ui/lib/constants/logs.ts` (KnownProvidersNames)
* ✅ Provider label added to `ui/lib/constants/logs.ts` (ProviderLabels)
* ✅ Provider added to OpenAPI spec enum (`docs/openapi/openapi.json`)
* ✅ Provider added to config schema (`transports/config.schema.json`) - 2 locations
* ✅ Provider listed in UI README (`ui/README.md`)
* ✅ Provider import added to `core/bifrost.go`
* ✅ Provider case added to `createBaseProvider` in `core/bifrost.go`
* ✅ Environment variable added to `.github/workflows/pr-tests.yml`
* ✅ Environment variable added to `.github/workflows/release-pipeline.yml` (4 jobs)

***

## Creating Provider Documentation

**MANDATORY**: Every new provider must have comprehensive documentation in the docs directory. This documentation helps users understand how the provider works, what parameters it supports, and any special considerations.

***

## Documentation File Location

Create a new MDX file at: `docs/providers/supported-providers/[provider_name].mdx`

**Example**: For a provider named "example", create: `docs/providers/supported-providers/example.mdx`

***

## Documentation Structure

Your provider documentation should follow this structure for consistency. **Reference complete examples**:

* **Groq**: `docs/providers/supported-providers/groq.mdx` (OpenAI-compatible provider)
* **Bedrock**: `docs/providers/supported-providers/bedrock.mdx` (Custom API provider with multiple features)
* **Cerebras**: `docs/providers/supported-providers/cerebras.mdx` (OpenAI-compatible, simple)
* **Mistral**: `docs/providers/supported-providers/mistral.mdx` (Transcription + chat support)
* **Ollama**: `docs/providers/supported-providers/ollama.mdx` (Local-first infrastructure)
