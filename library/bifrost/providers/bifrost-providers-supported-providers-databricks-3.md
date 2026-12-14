---
title: "Databricks: OAuth scopes"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/databricks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Databricks: OAuth scopes."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-databricks.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-databricks-2.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-databricks-4.md
---

# Databricks

> Source: https://docs.getbifrost.ai/providers/supported-providers/databricks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Databricks: OAuth scopes.

## OAuth scopes

Bifrost asks for all-apis by default when it mints a token. A service principal secret created without scopes has all-apis, so most keys need nothing here.

Databricks also lets an admin limit a secret to specific scopes when creating it, and the scopes can't be changed afterwards. A token request that names any scope the secret lacks fails with a 403 like this one:

```
access_denied Scopes 'all-apis' are not assigned to the client ...; the client has scope(s) [all-apis:read] that cannot send this request
```

For a secret like that, set scopes to what the secret has. Bifrost sends them space-separated in the token request. A read-only scope such as all-apis:read can't run inference, because querying a serving endpoint is a POST. Pick from the [Databricks API scopes](https://docs.databricks.com/api/workspace/scopes) by what the key does:

| Bifrost feature | Databricks API | Scope |
| - | - | - |
| Chat, Responses, embeddings on Model Serving | /serving-endpoints/chat/completions, /responses, /embeddings | model-serving |
| Unity AI Gateway | /ai-gateway/mlflow/v1/... | ai-gateway |
| Decisions | /api/2.0/ai-functions/ai-decide | ai-functions |

model-serving-inference doesn't work for Bifrost. It only covers the per-endpoint /serving-endpoints/{name}/invocations path, which Bifrost doesn't call, so Bifrost's paths answer its token with Invalid scope, required scopes: model-serving.

Model listing needs no scope. Bifrost lists Databricks models from its own catalog and never calls the workspace for them.

```json theme={null}
"databricks_key_config": {
  "workspace_url": "env.DATABRICKS_WORKSPACE_URL",
  "client_id": "env.DATABRICKS_CLIENT_ID",
  "client_secret": "env.DATABRICKS_CLIENT_SECRET",
  "scopes": ["model-serving"]
}
```

## OAuth scopes (cont. 1)

Bifrost doesn't try other scopes on its own. If the token mints but doesn't cover a call, for example a secret with only ai-gateway on a Model Serving request, Databricks rejects that call with Invalid scope, required scopes: ....

## Choosing a surface

With api_format: "auto" (the default) the model name decides:

* A catalog-qualified name — system.ai.claude-sonnet-4-5, or a <catalog>.<schema>.<service> Unity Catalog model service — routes to the Unity AI Gateway.
* A databricks-* name — databricks-claude-sonnet-4-5 — is a pay-per-token endpoint and routes to Model Serving.
* A model name that came from a key alias is sent exactly as configured; when it is bare it routes to Model Serving.
* Any other bare name — gpt-5.5, claude-opus-5 — is treated as a short name for a ready-to-use system.ai model and routes to the Unity AI Gateway with the system.ai. prefix added (see below).

Set api_format explicitly to pin one surface. For production, an explicit setting is safer than relying on the naming convention. Provisioned-throughput endpoints with a custom name need api_format: "model_serving" or a key alias, since nothing in their name separates them from a short gateway name.

Model aliases need no extra configuration: alias resolution rewrites the model to its upstream model_id before the provider sees it, so the surface is chosen from the upstream name.
