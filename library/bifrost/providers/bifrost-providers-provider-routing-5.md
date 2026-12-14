---
title: "Provider Routing: Allowed Models Behavior with Examples (cont. 3)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/provider-routing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Provider Routing: Allowed Models Behavior with Examples (cont. 3)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-provider-routing.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-4.md
  - by-subject/bifrost/providers/bifrost-providers-provider-routing-6.md
---

# Provider Routing

> Source: https://docs.getbifrost.ai/providers/provider-routing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Provider Routing: Allowed Models Behavior with Examples (cont. 3).

## Allowed Models Behavior with Examples (cont. 3)

> [tab] Aliases (Key-Level)
>
> Key Concept: Aliases are key-level mappings that allow user-friendly model names to map to provider-specific identifiers.
>
> How Aliases Work:
>
> * Defined at the Key level, not Virtual Key level
> * Structure: aliases: {"user-facing-name": "provider-specific-id"}
> * Alias key (left side): User-facing model name used in requests
> * Provider ID (right side): Provider-specific identifier sent to the API
>
> Azure OpenAI Example:
>
> Provider configuration with alias mapping:
>
> ```json theme={null}
> {
>   "providers": {
>     "azure": {
>       "keys": [
>         {
>           "name": "azure-prod-key",
>           "value": "your-api-key",
>           "aliases": {
>             "gpt-4o": "my-prod-gpt4o-deployment",
>             "gpt-4o-mini": "my-mini-deployment"
>           },
>           "azure_key_config": {
>             "endpoint": "https://your-resource.openai.azure.com"
>           }
>         }
>       ]
>     }
>   }
> }
> ```
>
> What Happens:
>
> 1. Allowed models derived from aliases: ["gpt-4o", "gpt-4o-mini"]
> 2. User requests with alias: {"model": "gpt-4o"}
> 3. Bifrost validates: gpt-4o is in derived allowed models ✅
> 4. Bifrost resolves alias: gpt-4o → my-prod-gpt4o-deployment
> 5. Sent to Azure: Uses my-prod-gpt4o-deployment as the deployment name
> 6. Pricing lookup: If pricing for resolved ID not found, falls back to alias gpt-4o
>
> Bedrock Example with Inference Profiles:
>
> ```json theme={null}
> {
>   "providers": {
>     "bedrock": {
>       "keys": [
>         {
>           "name": "bedrock-key",
>           "aliases": {
>             "claude-sonnet": "us.anthropic.claude-3-5-sonnet-20241022-v2:0",
>             "claude-opus": "us.anthropic.claude-3-opus-20240229-v1:0"
>           },
>           "bedrock_key_config": {
>             "access_key": "your-access-key",
>             "secret_key": "your-secret-key",
>             "region": "us-east-1"
>           }
>         }
>       ]
>     }
>   }
> }

## Allowed Models Behavior with Examples (cont. 4)

> ```
>
> What Happens:
>
> 1. Allowed models: ["claude-sonnet", "claude-opus"] (from alias keys)
> 2. User requests: {"model": "claude-sonnet"}
> 3. Bifrost validates: claude-sonnet in allowed models ✅
> 4. Resolves alias: claude-sonnet → us.anthropic.claude-3-5-sonnet-20241022-v2:0
> 5. Sent to Bedrock: Full ARN used in API call
>
> Priority of Model Restrictions:
>
> When determining allowed models for a key:
>
> ```
> 1. If key.models is NOT empty → Use key.models
> 2. Else if aliases exist → Use alias keys
> 3. Else → All models allowed (use Model Catalog)
> ```
>
> Example with Both:
>
> ```json theme={null}
> {
>   "keys": [
>     {
>       "models": ["gpt-4o", "gpt-3.5-turbo"], // Explicit restriction
>       "aliases": {
>         "gpt-4o": "my-deployment",
>         "gpt-4-turbo": "another-deployment" // NOT accessible!
>       },
>       "azure_key_config": {
>         "endpoint": "https://your-resource.openai.azure.com"
>       }
>     }
>   ]
> }
> ```
>
> Result: Only ["gpt-4o", "gpt-3.5-turbo"] allowed (models field takes priority)
>
> Vertex Example (similar pattern):
>
> ```json theme={null}
> {
>   "keys": [
>     {
>       "aliases": {
>         "claude-3-5-sonnet": "anthropic/claude-3-5-sonnet@20241022",
>         "gemini-pro": "google/gemini-1.5-pro"
>       },
>       "vertex_key_config": {
>         "project_id": "my-project",
>         "region": "us-central1"
>       }
>     }
>   ]
> }
> ```
>
> Use Cases for Aliases:
>
> * Azure: Map generic model names to specific deployment names in your Azure resource
> * Bedrock: Use short aliases for long inference profile ARNs
> * Vertex: Map to specific model versions or regional endpoints
> * Multi-environment: Different aliases per key (dev/staging/prod)
>
> Key Insight:
>
> ```
> User Request: {"model": "gpt-4o"}
>               ↓
> Validation: Check if "gpt-4o" in allowed models (derived from aliases)
>               ↓
> Mapping: aliases["gpt-4o"] → "my-prod-gpt4o-deployment"
>               ↓
