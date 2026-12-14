---
title: "Databricks: Legacy AI Gateway endpoints"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/databricks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Databricks: Legacy AI Gateway endpoints."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-databricks.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-databricks-7.md
---

# Databricks

> Source: https://docs.getbifrost.ai/providers/supported-providers/databricks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Databricks: Legacy AI Gateway endpoints.

## Legacy AI Gateway endpoints

Earlier Databricks workspaces expose a Beta-generation AI Gateway on a separate host, https://<workspace-id>.ai-gateway.cloud.databricks.com, with the MLflow surface at /mlflow/v1 rather than /ai-gateway/mlflow/v1.

That host is not addressable by this provider's base paths. To use it, configure a [custom provider](by-subject/bifrost/providers/bifrost-providers-custom-providers.md) with base_provider_type: openai and a Base URL of https://<workspace-id>.ai-gateway.cloud.databricks.com/mlflow, keyless, with an Authorization: Bearer <PAT> extra header. For the native Anthropic Messages surface on that host, use a second custom provider with base_provider_type: anthropic and a Base URL of .../anthropic, with List Models disabled.

## Reference Links

* [Query model APIs (model services)](https://docs.databricks.com/aws/en/ai-gateway/query-model-services)
* [Databricks Foundation Model APIs](https://docs.databricks.com/aws/en/machine-learning/foundation-model-apis/)
* [Foundation model REST API reference](https://docs.databricks.com/aws/en/machine-learning/foundation-model-apis/api-reference)
* [Supported foundation models on Model Serving](https://docs.databricks.com/aws/en/machine-learning/model-serving/foundation-model-overview)
* [OAuth machine-to-machine authentication](https://docs.databricks.com/aws/en/dev-tools/auth/oauth-m2m)
* [Track model usage](https://docs.databricks.com/aws/en/ai-gateway/usage-tracking)
