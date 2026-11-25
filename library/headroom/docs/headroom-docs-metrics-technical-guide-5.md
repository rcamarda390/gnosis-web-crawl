---
title: "Headroom Metrics — Dashboard Guide: Setup reference"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/metrics-technical-guide.md
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Headroom Metrics — Dashboard Guide: Setup reference."
relates_to:
  - by-subject/headroom/docs/headroom-docs-metrics-technical-guide.md
  - by-subject/headroom/docs/headroom-docs-metrics-technical-guide-4.md
  - by-subject/headroom/docs/headroom-docs-metrics-technical-guide-6.md
---

# Headroom Metrics — Dashboard Guide

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/metrics-technical-guide.md · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Headroom Metrics — Dashboard Guide: Setup reference.

## Setup reference

```bash
# Prometheus — nothing to do, GET /metrics is always on

# OpenTelemetry
pip install "headroom-ai[proxy,otel]"
export HEADROOM_OTEL_METRICS_ENABLED=1
export HEADROOM_OTEL_METRICS_ENDPOINT=https://otel.corp.example/v1/metrics
export HEADROOM_OTEL_METRICS_HEADERS="authorization=Bearer XXX"
export HEADROOM_OTEL_RESOURCE_ATTRIBUTES="service.instance.id=$HOSTNAME"
```

| Variable | Default | Notes |
|---|---|---|
| HEADROOM_OTEL_METRICS_ENABLED | 0 | Master switch |
| HEADROOM_OTEL_METRICS_EXPORTER | otlp_http | Or console. No gRPC exporter exists. |
| HEADROOM_OTEL_METRICS_ENDPOINT | unset | Passed verbatim — /v1/metrics is not appended |
| HEADROOM_OTEL_METRICS_HEADERS | unset | k=v,k2=v2 |
| HEADROOM_OTEL_METRICS_EXPORT_INTERVAL_MS | 10000 | |
| HEADROOM_OTEL_SERVICE_NAME | headroom-proxy | |
| HEADROOM_OTEL_RESOURCE_ATTRIBUTES | unset | Set service.instance.id here — Headroom doesn't, and replicas will collide |

Verify with curl -s localhost:8787/stats | jq .otel.

Multi-tenant labels: register_otel_metric_attribute_provider() adds request-scoped attributes (tenant, team, cost centre) to every OTel datapoint. Max 16 attributes, 256 chars each.

## Setup reference (cont. 1)

Air-gapped deployments: HEADROOM_OFFLINE=1 refuses every connection Headroom itself decides to make to a destination Headroom itself chose. That is the whole list, not a sample: the anonymous usage beacon (which is on by default), the update check, the license/usage reporter, OTLP metric and Langfuse trace export, HuggingFace / Kompress / fastembed model and tokenizer downloads (Python and Rust), the remote Kompress endpoint, the headroom install release-binary and codebase-memory-mcp downloads, litellm's import-time pricing-table refresh, CrewAI's import-time install tracking, the BFCL eval-dataset fetch and the provider SDK clients the eval harness drives, GitHub Copilot device-flow auth and token exchange, the Anthropic / Codex / Copilot subscription pollers, the OpenAI embedders, the Headroom Cloud compression modes in the ASGI and LiteLLM integrations, and the TLS diagnostics (headroom doctor --network endpoint checks and the certificate-chain re-probe after an upstream TLS failure).

Four things are deliberately still allowed, and they are the complete set of exceptions:

1. Your traffic through the proxy. Requests you send *through* Headroom are still forwarded to the upstream you configured. That is your traffic, not Headroom's, and an air-gapped deployment points it at an on-prem endpoint — refusing it would mean refusing to be a proxy.
2. Operator-configured local endpoints. Today that is exactly one thing: the Ollama embedder, whose address comes entirely from your configuration and defaults to http://localhost:11434. No hard-coded internet host is permitted under this exception.
3. Loopback. Health and readiness probes against your own proxy on 127.0.0.1 (headroom doctor, the installers, the MCP sidecar).
4. Paths an is_offline() check already makes unreachable, where no connection is ever built in the first place.
