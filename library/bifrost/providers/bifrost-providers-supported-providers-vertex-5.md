---
title: "Vertex AI: 3. API Key (Gemini and Fine-Tuned Models Only) (cont. 2)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Vertex AI: 3. API Key (Gemini and Fine-Tuned Models Only) (cont. 2)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-4.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-6.md
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Vertex AI: 3. API Key (Gemini and Fine-Tuned Models Only) (cont. 2).

## 3. API Key (Gemini and Fine-Tuned Models Only) (cont. 2)

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "vertex": {
>       "keys": [
>         {
>           "name": "vertex-api-key",
>           "value": "env.VERTEX_API_KEY",
>           "models": ["gemini-pro", "gemini-2.0-flash", "my-fine-tuned-model"],
>           "weight": 1.0,
>           "aliases": {
>             "my-fine-tuned-model": "123456789"
>           },
>           "vertex_key_config": {
>             "project_id": "env.VERTEX_PROJECT_ID",
>             "project_number": "env.VERTEX_PROJECT_NUMBER",
>             "region": "us-central1"
>           }
>         }
>       ]
>     }
>   }
> }
> ```
>
> > [!NOTE]
> >
> > On v1.4.x, use deployments inside vertex_key_config instead of the
> > top-level aliases field.

> [tab] Go SDK
>
> ```go theme={null}
> func (a *MyAccount) GetKeysForProvider(ctx *context.Context, provider schemas.ModelProvider) ([]schemas.Key, error) {
>     switch provider {
>     case schemas.Vertex:
>         return []schemas.Key{
>             {
>                 Value:  *schemas.NewSecretVar("env.VERTEX_API_KEY"), // only when using Gemini or fine-tuned models
>                 Models: []string{"gemini-pro", "gemini-2.0-flash", "my-fine-tuned-model"},
>                 Weight: 1.0,
>                 Aliases: schemas.KeyAliases{
>                     "my-fine-tuned-model": "123456789",
>                 },
>                 VertexKeyConfig: &schemas.VertexKeyConfig{
>                     ProjectID:     *schemas.NewSecretVar("env.VERTEX_PROJECT_ID"),
>                     ProjectNumber: *schemas.NewSecretVar("env.VERTEX_PROJECT_NUMBER"), // required for fine-tuned models
>                     Region:        *schemas.NewSecretVar("us-central1"),
>                 },
>             },
>         }, nil
>     }
>     return nil, fmt.Errorf("provider %s not supported", provider)
> }
> ```

## 3. API Key (Gemini and Fine-Tuned Models Only) (cont. 3)

> [!NOTE]
>
> Vertex AI support for fine-tuned models is currently in beta. Requests to
> non-Gemini fine-tuned models may fail, so please test and report any issues.

vertex_key_config fields:

| Field | Required | Description |
| - | - | - |
| project_id | Yes | Google Cloud project ID |
| region | Yes | GCP region (e.g., us-central1, eu-west1, global) |
| auth_credentials | No | Service account JSON string (leave empty for ADC) |
| project_number | No | GCP project number (required for fine-tuned models) |
| force_single_region | No | When true, always call region and skip multi-region promotion of multi-region-only models |
| use_session_routing | No | When true, send prompt_cache_key to Gemini models as session_id (see Session routing) |

Key-level fields:

| Field | Required | Description |
| - | - | - |
| value | No | Vertex API key (Gemini and fine-tuned models only; leave empty for Service Account / ADC) |
| aliases | No | Map model names to fine-tuned model IDs or endpoint identifiers (v1.5.0-prerelease2+) |
| models | Yes | Models this key can serve; use ["*"] to allow all |
