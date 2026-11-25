---
title: "Proxy Server: Security and networking"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Proxy Server: Security and networking."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-10.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-12.md
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Proxy Server: Security and networking.

## Security and networking

| Flag / env | Default | Effect |
|---|---|---|
| HEADROOM_PROXY_TOKEN | none | Require a token from non-loopback callers, as X-Headroom-Proxy-Token: <token> or Authorization: Bearer <token>. The token is removed from the request before it is forwarded upstream; clients that also send a provider credential should use X-Headroom-Proxy-Token and keep Authorization for the provider. Also gates the read-only operator routes (/stats-history, /quota, /subscription-window, /metrics), which otherwise answer loopback and trusted-CIDR callers only. A token holder also sees the per-request metadata /stats and /stats-lifetime withhold from other network callers. That metadata covers every caller of the proxy, so only share the token between clients that may see each other's traffic metadata; see [What the proxy token unlocks](https://github.com/docs/security-model#what-the-proxy-token-unlocks). |
| HEADROOM_ALLOW_UNAUTHENTICATED_BIND | false | Acknowledge a non-loopback bind (--host 0.0.0.0, ::, a LAN address) with no HEADROOM_PROXY_TOKEN. Without a token or this flag the proxy refuses to start, because /v1/* would relay upstream with the operator's credentials for every peer that can reach the port. Only set it when the runtime already restricts reachability (a container published on 127.0.0.1). |
| HEADROOM_COMPRESS_ALLOW_REMOTE | false | Allow non-loopback callers to reach POST /v1/compress and POST /v1/usage. Required to run Headroom as a remote gateway/sidecar; without it remote callers get 404. |

## Security and networking (cont. 1)

| Flag / env | Default | Effect |
|---|---|---|
| HEADROOM_OFFLINE | false | Air-gap mode: refuse every connection Headroom itself initiates — telemetry, update checks, license reporting, model/tokenizer/binary/dataset downloads, litellm's pricing-table refresh, CrewAI's install tracking, remote Kompress, OTLP and Langfuse export, Copilot auth, the subscription pollers, the OpenAI embedders, Headroom Cloud compression and the TLS diagnostics (headroom doctor --network reports them as skipped). Four things still work on purpose: forwarding your own requests to the upstream you configured, operator-configured local endpoints (the Ollama embedder), loopback health probes, and paths an is_offline() check already disables. Refusals surface as messages, not tracebacks. See the air-gap notes in docs/metrics-technical-guide.md. |
| HEADROOM_LICENSE | unset | Licence token, read by core and every licensed extension. HEADROOM_LICENSE_KEY is a deprecated alias for one release and logs a warning. A licence on its own sends nothing to Headroom. |
| HEADROOM_USAGE_REPORTING | false | Set 1 to let the proxy validate the licence and post aggregate usage counts (no content) to the Headroom cloud. Off unless set; HEADROOM_OFFLINE still overrides it. |
| --stateless / HEADROOM_STATELESS | false | Keep all state in memory; no filesystem writes (disables logs, memory, TOIN). |
| HEADROOM_STRIP_INTERNAL_HEADERS | enabled | Strip internal x-headroom-* headers before forwarding upstream. |
| HEADROOM_TLS_STRICT | strict | Set 0 to relax CA-constraint checks behind a corporate TLS-inspection proxy. |
| HEADROOM_CERT_STORE | system,bundled | Trusted roots for upstream TLS: OS certificate store and/or certifi. See [Corporate Networks](https://github.com/docs/corporate-networks). |
| HEADROOM_CA_BUNDLE | unset | Extra PEM roots (e.g. a Zscaler root) added to the trusted set. |

## Performance

| Flag / env | Default | Effect |
|---|---|---|
| --embedding-server / HEADROOM_EMBEDDING_SERVER | off | Share one ONNX embedder across workers (~600 MB RSS saved). |
| --compression-max-workers / HEADROOM_COMPRESSION_MAX_WORKERS | CPU count | Bound the CPU-bound compression threadpool. |

Full JSON config

For programmatic deployment you can pass an entire proxy config as JSON via HEADROOM_PROXY_CONFIG_JSON, or point HEADROOM_CONFIG_DIR / HEADROOM_WORKSPACE_DIR at custom roots (see [Filesystem Contract](https://github.com/docs/filesystem-contract)).
