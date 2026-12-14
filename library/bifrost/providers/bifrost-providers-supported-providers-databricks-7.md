---
title: "Databricks: System One models (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/databricks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Databricks: System One models (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-databricks.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-databricks-6.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-databricks-8.md
---

# Databricks

> Source: https://docs.getbifrost.ai/providers/supported-providers/databricks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Databricks: System One models (cont. 1).

## System One models (cont. 1)

* Images by reference. An input_image part with an id reaches the model as TypeSafe assets, as on [TypeSafe](by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe.md), and Bifrost adds the TypeSafe-Danger-Zone-Images: true header that Jev requires. Overriding it to unsupported in the provider's Beta Headers settings, or setting network_config.beta_header_overrides to {"typesafe-danger-zone-images": false}, stops it. An inline input_image part without an id is rejected by Bifrost with a 400.
* Errors. Databricks' own errors pass through with their status, error_code, and message, such as a 422 for an invalid request or a 400 for an image the model rejects (Invalid image dimensions).
* Reported model. The response names the model the gateway served, such as databricks-openjev-qwen35-4b or jev-1.14.0.
* Usage. Input and output tokens are reported, images included, and a decision is priced from the model catalog, at \$0 until it lists the model's rates.

Any other Databricks model returns unsupported_operation for decisions; with [convert_decision_to_responses](by-subject/bifrost/features/bifrost-features-compat-plugin.md) on, it is emulated on the endpoint's Responses API instead. A [router](by-subject/bifrost/features/bifrost-features-routers.md) can use ai_decide or a System One model as its classifier.

## Usage attribution

With forward_gateway_tags enabled, Bifrost sends the resolved governance labels to Databricks on each request:

```http theme={null}
Databricks-Ai-Gateway-Request-Tags: {"customer":"acme","team":"platform","virtual_key":"vk-prod"}
```

Databricks records these against the request for its own usage tracking, so Databricks-side cost reporting can be sliced the same way Bifrost's is. Only display names are sent, never user identifiers. A tag header you supply yourself (via an x-bf-eh-databricks-ai-gateway-request-tags request header) takes precedence.

Bifrost's own telemetry is unaffected and remains the cross-provider view.

## Cost tracking

Databricks pricing depends on the model, the serving configuration (pay-per-token vs provisioned throughput), the service tier, and cached-token behaviour. Bifrost prices Databricks requests from the model catalog rather than a flat provider rate. Databricks returns the standard OpenAI-shaped usage object, including reasoning_tokens and cache_read_input_tokens / cache_creation_input_tokens where the model supports them.

## Troubleshooting

| Symptom | Cause |
| - | - |
| databricks workspace url is not set | No workspace_url on the key. config.json and the UI require it; only the Go SDK also accepts a provider-level base_url as the workspace host. |
| databricks key has no credentials | Neither a key value nor a complete service principal pair. |
| 403 access_denied Scopes 'all-apis' are not assigned to the client | The service principal's secret was created with scopes. Set scopes on the key. See OAuth scopes. |
| 403 Invalid scope, required scopes: ... | The token's scopes don't cover this call. Add the named scope to scopes, which needs a secret that has it. See OAuth scopes. |
| 403 with PERMISSION_DENIED | The principal lacks EXECUTE on the model service, or query access to the serving endpoint. Bifrost surfaces this as an authorization error rather than a missing model. |
| 404 on a model that exists | The request went to the wrong surface. Set api_format explicitly. |
| A model is missing from the model list | Databricks models are listed from Bifrost's model catalog, not from the workspace. Any serving endpoint or model service can still be called by name; api_format only affects routing, not listing. |
