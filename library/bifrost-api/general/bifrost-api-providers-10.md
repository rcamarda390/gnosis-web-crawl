---
title: "Providers: POST /api/providers: request body (cont. 2)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Providers: POST /api/providers: request body (cont. 2)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-providers.md
  - by-subject/bifrost-api/general/bifrost-api-providers-9.md
  - by-subject/bifrost-api/general/bifrost-api-providers-11.md
---

# Providers

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#providers · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Providers: POST /api/providers: request body (cont. 2).

## POST /api/providers: request body (cont. 2)

      - type: string. Source type of the value. One of: plain_text, env, vault
  - default_request_timeout_in_seconds: integer. Default timeout for requests
  - max_retries: integer. Maximum number of retries
  - retry_backoff_initial: integer (int64). Initial backoff duration in milliseconds
  - retry_backoff_max: integer (int64). Maximum backoff duration in milliseconds
  - insecure_skip_verify: boolean. Disable TLS certificate verification for provider connections. This bypasses server certificate validation and should be used only as a last resort when a trusted CA chain cannot be configured. Prefer ca_cert_pem for self-signed or private CA deployments.
  - ca_cert_pem: string. PEM-encoded CA certificate to trust for provider endpoint connections (e.g. self-signed or internal CA)
  - stream_idle_timeout_in_seconds: integer. Idle timeout per stream chunk in seconds (0 = use the default of 60s)
  - keep_alive_timeout_in_seconds: integer. Idle keep-alive for pooled connections in seconds; set below the upstream server's keep-alive to avoid reusing connections it has already closed (default 30s)
  - max_conns_per_host: integer. Maximum TCP connections per provider host (default 5000)
  - enforce_http2: boolean. Force HTTP/2 on provider connections (relevant for net/http-based providers such as Bedrock)
  - http2_ping_interval_in_seconds: integer. Seconds of stream idle before an HTTP/2 keepalive PING (0 = disabled; only applies with enforce_http2)
  - beta_header_overrides: object, map of string to boolean. Override default beta header support for this provider. Keys are beta header prefixes such as redact-thinking-; values enable or disable them.

## POST /api/providers: request body (cont. 3)

  - allow_private_network: boolean. Allow connections to RFC 1918 private IPs (10.x, 172.16.x, 192.168.x). Enable for providers on a k8s pod network, LAN, or private VPC. Loopback addresses (localhost, 127.0.0.1, ::1) remain allowed regardless of this setting. Link-local addresses (169.254.x.x) are always blocked.. Default: false
- concurrency_and_buffer_size: ConcurrencyAndBufferSize. Concurrency settings
  - concurrency: integer. Number of concurrent operations
  - buffer_size: integer. Size of the buffer
- proxy_config: object. Proxy configuration
  - type: string. One of: none, http, socks5, environment
  - url: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
      - type: string. Source type of the value. One of: plain_text, env, vault
  - username: one of: string, object. A secret-capable value. Serialized as an object with the resolved value plus reference metadata; on input, a bare string is also accepted — plain text, env.VAR_NAME, or vault.path/to/secret (references resolve at runtime and only the reference is persisted).
    - variant 1: string. Bare input form — plain text, env.VAR_NAME, or vault.path/to/secret
    - variant 2: object. Resolved form, as returned by GET responses
      - value: string. Resolved value (redacted in GET responses for secret fields)
      - ref: string. Source reference (env.VAR_NAME or vault.path); empty for plain-text values
