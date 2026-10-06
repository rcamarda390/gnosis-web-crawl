---
title: "Databricks: Parameter support per model (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/databricks.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Databricks: Parameter support per model (cont. 1)."
relates_to: ["bifrost-providers-supported-providers-databricks", "bifrost-providers-supported-providers-databricks-4"]
---

# Databricks

> Source: https://docs.getbifrost.ai/providers/supported-providers/databricks.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Databricks: Parameter support per model (cont. 1).

## Parameter support per model (cont. 1)

Anthropic-native fields — `context_management`, `cache_control`, `speed`, `inference_geo`, `task_budget`, `container`, `mcp_servers` — are always dropped, whatever the model. Both Databricks surfaces are OpenAI-shaped and reject them even on Claude endpoints.

## Provisioned throughput

A provisioned-throughput endpoint uses the same request format as a pay-per-token one. Address it by its endpoint name on the Model Serving surface — no separate configuration.

## Usage attribution

With `forward_gateway_tags` enabled, Bifrost sends the resolved governance labels to Databricks on each request:

```http theme={null}
Databricks-Ai-Gateway-Request-Tags: {"customer":"acme","team":"platform","virtual_key":"vk-prod"}
```

Databricks records these against the request for its own usage tracking, so Databricks-side cost reporting can be sliced the same way Bifrost's is. Only display names are sent, never user identifiers. A tag header you supply yourself (via an `x-bf-eh-databricks-ai-gateway-request-tags` request header) takes precedence.

Bifrost's own telemetry is unaffected and remains the cross-provider view.

## Cost tracking

Databricks pricing depends on the model, the serving configuration (pay-per-token vs provisioned throughput), the service tier, and cached-token behaviour. Bifrost prices Databricks requests from the model catalog rather than a flat provider rate. Databricks returns the standard OpenAI-shaped `usage` object, including `reasoning_tokens` and `cache_read_input_tokens` / `cache_creation_input_tokens` where the model supports them.

## Troubleshooting

| Symptom | Cause |
| - | - |
| `databricks workspace url is not set` | No `workspace_url` on the key. `config.json` and the UI require it; only the Go SDK also accepts a provider-level `base_url` as the workspace host. |
| `databricks key has no credentials` | Neither a key `value` nor a complete service principal pair. |
| 403 with `PERMISSION_DENIED` | The principal lacks `EXECUTE` on the model service, or query access to the serving endpoint. Bifrost surfaces this as an authorization error rather than a missing model. |
| 404 on a model that exists | The request went to the wrong surface. Set `api_format` explicitly. |
| A model is missing from the model list | Databricks models are listed from Bifrost's model catalog, not from the workspace. Any serving endpoint or model service can still be called by name; `api_format` only affects routing, not listing. |

## Legacy AI Gateway endpoints

Earlier Databricks workspaces expose a Beta-generation AI Gateway on a separate host, `https://<workspace-id>.ai-gateway.cloud.databricks.com`, with the MLflow surface at `/mlflow/v1` rather than `/ai-gateway/mlflow/v1`.

That host is not addressable by this provider's base paths. To use it, configure a [custom provider](/providers/custom-providers) with `base_provider_type: openai` and a Base URL of `https://<workspace-id>.ai-gateway.cloud.databricks.com/mlflow`, keyless, with an `Authorization: Bearer <PAT>` extra header. For the native Anthropic Messages surface on that host, use a second custom provider with `base_provider_type: anthropic` and a Base URL of `.../anthropic`, with List Models disabled.

## Reference Links

* [Query model APIs (model services)](https://docs.databricks.com/aws/en/ai-gateway/query-model-services)
* [Databricks Foundation Model APIs](https://docs.databricks.com/aws/en/machine-learning/foundation-model-apis/)
* [Foundation model REST API reference](https://docs.databricks.com/aws/en/machine-learning/foundation-model-apis/api-reference)
* [Supported foundation models on Model Serving](https://docs.databricks.com/aws/en/machine-learning/model-serving/foundation-model-overview)
* [OAuth machine-to-machine authentication](https://docs.databricks.com/aws/en/dev-tools/auth/oauth-m2m)
* [Track model usage](https://docs.databricks.com/aws/en/ai-gateway/usage-tracking)

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
