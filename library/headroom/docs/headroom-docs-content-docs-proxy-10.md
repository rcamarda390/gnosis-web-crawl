---
title: "Proxy Server: Observability"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Proxy Server: Observability."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-9.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-11.md
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Proxy Server: Observability.

## Observability

| Flag / env | Default | Effect |
|---|---|---|
| --telemetry / HEADROOM_TELEMETRY | off | Local-only usage stats for your own /stats, /metrics, and dashboard. Nothing leaves the machine. |
| --log-file / HEADROOM_LOG_FILE | none | JSONL request/response log. |
| --log-messages | false | Include full message bodies in the log (may contain sensitive data). |
| HEADROOM_LOG_PAYLOAD_PREVIEW | off | Include up to 4 KB of the retrieved [CCR](https://github.com/docs/ccr) payload in each headroom_retrieve line of the runtime log (~/.headroom/logs/proxy-<port>.log). Off by default: the payload is verbatim tool-result content and can carry source code, credentials the redactor does not recognize, or customer data; the log otherwise records byte counts only. Turn it on with 1/true/yes/on. Do not share a log captured with this on. |
| HEADROOM_LOG_LEVEL | warning | uvicorn's log level (critical, error, warning, info, debug, trace). Raise to info for the per-request access log when diagnosing a deployed proxy. An unrecognized value warns and falls back to warning. |
| HEADROOM_OTEL_METRICS_ENABLED | false | Export OpenTelemetry metrics (HEADROOM_OTEL_METRICS_ENDPOINT, …). See [OTLP export](https://github.com/docs/metrics#opentelemetry-otlp-export). |
| HEADROOM_LANGFUSE_ENABLED | false | Emit Langfuse traces (LANGFUSE_PUBLIC_KEY / LANGFUSE_SECRET_KEY). |

See [Metrics](https://github.com/docs/metrics) for the Prometheus and Grafana setup.

#### Who can read the logs

Headroom writes the runtime log (~/.headroom/logs/proxy-<port>.log) and, when
--log-file is set, the JSONL request log. Both can hold request and response
content — --log-messages bodies, wire-debug dumps, and CCR payload previews
when they are enabled.

## Observability (cont. 1)

- Linux and macOS: every log file Headroom creates is 0600, owner-read/write
  only, and so is every rotated backup (proxy-8000.log.1, …). This is not
  conditional on which content switch is on. If the log path already exists as a
  symlink, Headroom refuses to log rather than write through it, and says so.
- Windows: Headroom restricts the log file too, through an NTFS ACL —
  Python has no ACL API, so this goes directly through ctypes rather than a
  third-party dependency. The DACL it sets grants access to exactly the
  current user, replacing (not merging with) whatever was inherited from the
  parent directory. This can fail for reasons unrelated to Headroom's own
  code — a non-NTFS volume, a missing privilege — so the proxy re-reads the
  file afterward to confirm, and only logs a warning at startup if that
  check fails. If you see that warning, keep %USERPROFILE%\.headroom (or
  your chosen --log-file path) off shared volumes and out of directories
  with broadened permissions.

A log shipper or sidecar running as a different user or group cannot read the
runtime log on Linux/macOS. Run the collector as the same user, or copy the file
with a privileged job.
