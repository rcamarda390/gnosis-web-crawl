---
title: "Pub/Sub: Configuration reference"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/pubsub.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Pub/Sub: Configuration reference."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-pubsub.md
  - by-subject/bifrost/features/bifrost-features-observability-pubsub-3.md
---

# Pub/Sub

> Source: https://docs.getbifrost.ai/features/observability/pubsub.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Pub/Sub: Configuration reference.

## Configuration reference

| Field | Type | Required | Default | Description |
| - | - | - | - | - |
| project_id | string | ✅ | — | The GCP project ID that contains the Pub/Sub topic. |
| topic_id | string | ✅ | — | The Pub/Sub topic ID — just the ID, not the full projects/.../topics/... resource name. |
| service_account_key | string \| SecretVar | ❌ | — | Service account JSON key used to authenticate. Omit to use Application Default Credentials. Supports env.VAR_NAME. |
| auto_create_topic | boolean | ❌ | false | Create the topic at startup if it does not exist. Requires the pubsub.topics.create permission. |
| disable_content_logging | boolean | ❌ | false | Strip input/output message content from traces before publishing. |
| excluded_attributes | string[] | ❌ | — | Span attribute names to leave out of published traces. See Excluding attributes. |
| request_headers | string[] | ❌ | — | Request-header name patterns to capture and embed in traces. Supports wildcards (e.g. x-custom-*). |
| plugin_span_filter | object | ❌ | — | Controls which plugin spans are included in published payloads. See Filtering plugin spans. |

## Authentication

The connector authenticates to Google Cloud in one of two ways:

### Application Default Credentials (ADC)

Omit service_account_key to use [Application Default Credentials](https://cloud.google.com/docs/authentication/application-default-credentials). This is the recommended approach when Bifrost runs on GCP infrastructure (GKE Workload Identity, Compute Engine, Cloud Run) where credentials are provided by the environment. No key material is stored in Bifrost.

```json theme={null}
{
  "project_id": "my-gcp-project",
  "topic_id": "bifrost-traces"
}
```

### Explicit service account key

Supply a service account JSON key via service_account_key when running outside GCP or when you need a dedicated identity. The service account needs the pubsub.topics.publish permission on the topic (the roles/pubsub.publisher role), plus pubsub.topics.create if auto_create_topic is enabled.

```json theme={null}
{
  "project_id": "my-gcp-project",
  "topic_id": "bifrost-traces",
  "service_account_key": "env.PUBSUB_SERVICE_ACCOUNT_KEY"
}
```

> [!WARNING]
>
> Always reference service_account_key via an environment variable (env.PUBSUB_SERVICE_ACCOUNT_KEY) rather than embedding the JSON key directly in config.json or the database.

## Stripping message content

When disable_content_logging is true, the connector removes all input and output message content from spans before serializing to JSON. Span metadata — timing, token counts, model, provider, cost, and status — is preserved.

This is useful when downstream subscribers should not have access to the actual prompt and completion text for compliance or access-control reasons.

> [!NOTE]
>
> This flag is independent of the global client.disable_content_logging, which governs the Bifrost log store only. Set both if content must be suppressed everywhere.

## Capturing request headers

By default, no request headers are embedded in the trace payload. Set request_headers to a list of header name patterns to include:

```json theme={null}
{
  "request_headers": ["x-tenant-id", "x-request-source", "x-custom-*"]
}
```

Patterns support exact names and wildcards: x-custom-* captures all headers with that prefix. * captures every header including Authorization — use with caution.

Captured headers appear under RequestHeaders in the published JSON.
