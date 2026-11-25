---
title: "Kafka: Configuration reference"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/kafka.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Kafka: Configuration reference."
relates_to:
  - by-subject/bifrost/features/bifrost-features-observability-kafka.md
  - by-subject/bifrost/features/bifrost-features-observability-kafka-3.md
---

# Kafka

> Source: https://docs.getbifrost.ai/features/observability/kafka.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Kafka: Configuration reference.

## Configuration reference

| Field | Type | Required | Default | Description |
| - | - | - | - | - |
| brokers | string[] | ✅ | — | Kafka broker addresses (e.g. ["localhost:9092"]). At least one required. |
| topic | string | ✅ | — | Kafka topic to publish traces to. |
| tls_enabled | boolean | ❌ | false | Enable TLS for broker connections. |
| ca_cert | string \| SecretVar | ❌ | — | PEM-encoded CA certificate to verify the broker's TLS cert. Omit to use the system CA pool. Supports env.VAR_NAME. |
| sasl_enabled | boolean | ❌ | false | Enable SASL authentication. Requires sasl to also be configured. |
| sasl.mechanism | string | ✅ (if SASL) | — | Authentication mechanism: PLAIN, SCRAM-SHA-256, or SCRAM-SHA-512. No default — must be set explicitly. |
| sasl.username | string \| SecretVar | ✅ (if SASL) | — | SASL username. Supports env.VAR_NAME. |
| sasl.password | string \| SecretVar | ✅ (if SASL) | — | SASL password. Supports env.VAR_NAME. |
| compression | string | ❌ | none | Compression codec: none, gzip, snappy, lz4, or zstd. |
| batch_size | integer | ❌ | 100 | Maximum number of messages batched per write. |
| flush_interval_ms | integer | ❌ | 1000 | Maximum milliseconds to wait before flushing a batch. |
| auto_create_topic | boolean | ❌ | false | Create the topic at startup if it does not exist. Requires broker admin permissions. |
| disable_content_logging | boolean | ❌ | false | Strip input/output message content from traces before publishing. |
| excluded_attributes | string[] | ❌ | — | Span attribute names to leave out of published traces. See Excluding attributes. |
| request_headers | string[] | ❌ | — | Request-header patterns to capture and embed in traces. Supports wildcards (e.g. x-custom-*). |
| plugin_span_filter | object | ❌ | — | Controls which plugin spans are included in published payloads. See Filtering plugin spans. |

## Security

### TLS

Enable tls_enabled to encrypt the connection to your brokers. If your broker uses a certificate signed by a private CA, supply the PEM-encoded CA certificate via ca_cert. Omit ca_cert to fall back to the system CA pool, which is appropriate for brokers with publicly signed certificates.

```json theme={null}
{
  "tls_enabled": true,
  "ca_cert": "env.KAFKA_CA_CERT"
}
```

> [!WARNING]
>
> Always reference ca_cert via an environment variable (env.KAFKA_CA_CERT) rather than embedding PEM text directly in config.json or the database.

### SASL authentication

The connector supports three SASL mechanisms:

| Mechanism | Description |
| - | - |
| PLAIN | Username/password in plaintext at the protocol layer |
| SCRAM-SHA-256 | SCRAM challenge-response with SHA-256 digest |
| SCRAM-SHA-512 | SCRAM challenge-response with SHA-512 digest |

```json theme={null}
{
  "sasl_enabled": true,
  "sasl": {
    "mechanism": "PLAIN",
    "username": "env.KAFKA_USERNAME",
    "password": "env.KAFKA_PASSWORD"
  }
}
```

> [!NOTE]
>
> PLAIN sends credentials in cleartext at the protocol level. Always enable tls_enabled: true alongside PLAIN in production to prevent credential exposure.

## Stripping message content

When disable_content_logging is true, the connector removes all input and output message content from spans before serializing to JSON. Span metadata — timing, token counts, model, provider, cost, and status — is preserved.

This is useful when downstream consumers should not have access to the actual prompt and completion text for compliance or access-control reasons.

> [!NOTE]
>
> This flag is independent of the global client.disable_content_logging, which governs the Bifrost log store only. Set both if content must be suppressed everywhere.
