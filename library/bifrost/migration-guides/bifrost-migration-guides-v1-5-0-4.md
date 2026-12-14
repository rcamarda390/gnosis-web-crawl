---
title: "Migrating to v1.5.0: Azure"
category: migration-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/migration-guides/v1.5.0.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Migrating to v1.5.0: Azure."
relates_to:
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0.md
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0-3.md
  - by-subject/bifrost/migration-guides/bifrost-migration-guides-v1-5-0-5.md
---

# Migrating to v1.5.0

> Source: https://docs.getbifrost.ai/migration-guides/v1.5.0.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Migrating to v1.5.0: Azure.

## Azure

Before:

```json theme={null}
{
  "providers": {
    "azure": {
      "keys": [{
        "value": "env.AZURE_API_KEY",
        "azure_key_config": {
          "endpoint": "env.AZURE_ENDPOINT",
          "deployments": {
            "gpt-4o": "my-gpt4o-deployment",
            "gpt-4o-mini": "my-mini-deployment"
          }
        }
      }]
    }
  }
}
```

After:

```json theme={null}
{
  "providers": {
    "azure": {
      "keys": [{
        "value": "env.AZURE_API_KEY",
        "azure_key_config": {
          "endpoint": "env.AZURE_ENDPOINT"
        },
        "aliases": {
          "gpt-4o": "my-gpt4o-deployment",
          "gpt-4o-mini": "my-mini-deployment"
        }
      }]
    }
  }
}
```

## Bedrock

> [!WARNING]
>
> bedrock_key_config.deployments is a legacy field and is removed in v1.5.0 config semantics. Some setups/builds may still accept it for backward compatibility, but do not rely on it - migrate to aliases to avoid silent breakage and future removal.

Before:

```json theme={null}
{
  "bedrock_key_config": {
    "region": "env.AWS_REGION",
    "deployments": {
      "claude-3-5-sonnet": "arn:aws:bedrock:us-east-1::foundation-model/anthropic.claude-3-5-sonnet-20241022-v2:0"
    }
  }
}
```

After:

```json theme={null}
{
  "bedrock_key_config": {
    "region": "env.AWS_REGION"
  },
  "aliases": {
    "claude-3-5-sonnet": "arn:aws:bedrock:us-east-1::foundation-model/anthropic.claude-3-5-sonnet-20241022-v2:0"
  }
}
```

## Vertex

Before:

```json theme={null}
{
  "vertex_key_config": {
    "project_id": "env.VERTEX_PROJECT_ID",
    "project_number": "env.VERTEX_PROJECT_NUMBER",
    "region": "env.VERTEX_REGION",
    "auth_credentials": "env.VERTEX_AUTH_CREDENTIALS",
    "deployments": {
      "gemini-2.0-flash": "projects/my-project/locations/us-central1/endpoints/123456"
    }
  }
}
```

After:

```json theme={null}
{
  "vertex_key_config": {
    "project_id": "env.VERTEX_PROJECT_ID",
    "project_number": "env.VERTEX_PROJECT_NUMBER",
    "region": "env.VERTEX_REGION",
    "auth_credentials": "env.VERTEX_AUTH_CREDENTIALS"
  },
  "aliases": {
    "gemini-2.0-flash": "projects/my-project/locations/us-central1/endpoints/123456"
  }
}
```

## Replicate

The Replicate key config is also restructured. The deployments map is gone. A new boolean use_deployments_endpoint controls whether requests are routed through the [Deployments API](https://replicate.com/docs/reference/http#deployments.predictions.create) (private, fixed hardware) or the standard Models API.

Before:

```json theme={null}
{
  "replicate_key_config": {
    "deployments": {
      "my-model": "owner/model-name/version-hash"
    }
  }
}
```

After:

```json theme={null}
{
  "replicate_key_config": {
    "use_deployments_endpoint": true
  },
  "aliases": {
    "my-model": "owner/model-name"
  }
}
```

| Old field | New field | Notes |
| - | - | - |
| replicate_key_config.deployments | Removed | Use top-level aliases |
| *(new)* | replicate_key_config.use_deployments_endpoint | bool, default false |

## Breaking Change 11: Go SDK - ExtraFields Model Fields Renamed

ModelRequested string has been replaced by two fields on BifrostResponseExtraFields and BifrostErrorExtraFields.

Before:

```go theme={null}
model := response.ExtraFields.ModelRequested
```

After:

```go theme={null}
// The alias the caller passed as "model" in the request
original := response.ExtraFields.OriginalModelRequested

// The actual identifier sent to the provider API
// Equals OriginalModelRequested when no alias is configured
resolved := response.ExtraFields.ResolvedModelUsed
```

The same rename applies to BifrostErrorExtraFields.

JSON tag changes:

| Old | New |
| - | - |
| "model_requested" | "original_model_requested" + "resolved_model_used" |

## Breaking Change 12: Go SDK - StreamAccumulatorResult Field Renamed

Model string has been replaced by two fields on StreamAccumulatorResult (returned by tracer streaming accumulation methods).

Before:

```go theme={null}
result.Model
```

After:

```go theme={null}
result.RequestedModel // original alias from the caller
result.ResolvedModel  // actual model identifier used by the provider
```
