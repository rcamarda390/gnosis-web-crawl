---
title: "Providers: PUT /api/providers/{provider}: request body (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Providers: PUT /api/providers/{provider}: request body (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-providers.md
  - by-subject/bifrost-api/general/bifrost-api-providers-19.md
  - by-subject/bifrost-api/general/bifrost-api-providers-21.md
---

# Providers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Providers: PUT /api/providers/{provider}: request body (cont. 1).

## PUT /api/providers/{provider}: request body (cont. 1)

- network_config: NetworkConfig, required. Network configuration for provider connections
  - base_url: string. Base URL for the provider (optional). For Bedrock, only the host is used, as the bedrock-runtime host for all inference; a key's bedrock_key_config.endpoints.runtime takes precedence.
  - extra_headers: object, map of string to string. Additional headers to include in requests. A value may be a literal, an env.VAR_NAME reference, or a vault.path reference; references are resolved at load time and only the reference is stored. Literal values are masked in API responses while env/vault references stay visible as references; on update, a masked value sent back under the same header name keeps the stored value, while a masked value under a new or renamed header, or on provider create, is rejected with 400.
  - extra_headers_secret_vars: object, map of string to one of: string, object. Response only. The same headers as extra_headers, as SecretVar objects (value, ref, type) so clients can tell literals from env/vault references without parsing prefixes. Literal values are <REDACTED>. Ignored on input; send extra_headers to change headers.
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
  - default_request_timeout_in_seconds: integer. Default timeout for requests
  - max_retries: integer. Maximum number of retries
  - retry_backoff_initial: integer (int64). Initial backoff duration in milliseconds
  - retry_backoff_max: integer (int64). Maximum backoff duration in milliseconds

## PUT /api/providers/{provider}: request body (cont. 2)

  - insecure_skip_verify: boolean. Disable TLS certificate verification for provider connections. This bypasses server certificate validation and should be used only as a last resort when a trusted CA chain cannot be configured. Prefer ca_cert_pem for self-signed or private CA deployments.
  - ca_cert_pem: string. PEM-encoded CA certificate to trust for provider endpoint connections (e.g. self-signed or internal CA)
  - stream_idle_timeout_in_seconds: integer. Idle timeout per stream chunk in seconds (0 = use the default of 60s)
  - keep_alive_timeout_in_seconds: integer. Idle keep-alive for pooled connections in seconds; set below the upstream server's keep-alive to avoid reusing connections it has already closed (default 30s)
  - max_conns_per_host: integer. Maximum TCP connections per provider host (default 5000)
  - enforce_http2: boolean. Force HTTP/2 on provider connections (relevant for net/http-based providers such as Bedrock)
  - http2_ping_interval_in_seconds: integer. Seconds of stream idle before an HTTP/2 keepalive PING (0 = disabled; only applies with enforce_http2)
  - beta_header_overrides: object, map of string to boolean. Override default beta header support for this provider. Keys are beta header prefixes such as redact-thinking-; values enable or disable them.
  - allow_private_network: boolean. Allow connections to RFC 1918 private IPs (10.x, 172.16.x, 192.168.x). Enable for providers on a k8s pod network, LAN, or private VPC. Loopback addresses (localhost, 127.0.0.1, ::1) remain allowed regardless of this setting. Link-local addresses (169.254.x.x) are always blocked.. Default: false
- concurrency_and_buffer_size: ConcurrencyAndBufferSize, required. Concurrency settings
  - concurrency: integer. Number of concurrent operations
  - buffer_size: integer. Size of the buffer
- proxy_config: one of: object, null. Send null to remove the provider's proxy configuration.
  - variant 1: object. Proxy configuration
