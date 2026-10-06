---
title: "Proxy Server: Observability (cont. 1)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Proxy Server: Observability (cont. 1)."
relates_to: ["headroom-docs-content-docs-proxy", "headroom-docs-content-docs-proxy-8", "headroom-docs-content-docs-proxy-10"]
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Proxy Server: Observability (cont. 1).

## Observability (cont. 1)

- **Linux and macOS:** every log file Headroom creates is `0600`, owner-read/write
  only, and so is every rotated backup (`proxy-8000.log.1`, …). This is not
  conditional on which content switch is on. If the log path already exists as a
  symlink, Headroom refuses to log rather than write through it, and says so.
- **Windows:** **Headroom does not restrict the log file.** Read access on NTFS is
  decided by the file's ACL; `chmod` there only toggles the read-only attribute,
  and Python has no API for setting an ACL, so Headroom does not claim a
  protection it cannot establish. The log inherits the ACL of the directory it
  is written into, and the proxy logs a warning at startup saying so. Keep
  `%USERPROFILE%\.headroom` (or your chosen `--log-file` path) off shared
  volumes and out of directories with broadened permissions.

A log shipper or sidecar running as a different user or group cannot read the
runtime log on Linux/macOS. Run the collector as the same user, or copy the file
with a privileged job.

## Security and networking

| Flag / env | Default | Effect |
|---|---|---|
| `HEADROOM_PROXY_TOKEN` | none | Require a token from non-loopback callers, as `X-Headroom-Proxy-Token: <token>` or `Authorization: Bearer <token>`. The token is removed from the request before it is forwarded upstream; clients that also send a provider credential should use `X-Headroom-Proxy-Token` and keep `Authorization` for the provider. Also gates the read-only operator routes (`/stats-history`, `/quota`, `/subscription-window`, `/metrics`), which otherwise answer loopback and trusted-CIDR callers only. |
| `HEADROOM_ALLOW_UNAUTHENTICATED_BIND` | `false` | Acknowledge a non-loopback bind (`--host 0.0.0.0`, `::`, a LAN address) with **no** `HEADROOM_PROXY_TOKEN`. Without a token or this flag the proxy refuses to start, because `/v1/*` would relay upstream with the operator's credentials for every peer that can reach the port. Only set it when the runtime already restricts reachability (a container published on `127.0.0.1`). |
| `HEADROOM_COMPRESS_ALLOW_REMOTE` | `false` | Allow non-loopback callers to reach [`POST /v1/compress`](#post-v1compress) and `POST /v1/usage`. Required to run Headroom as a remote gateway/sidecar; without it remote callers get `404`. |
| `--offline` / `HEADROOM_OFFLINE` | `false` | Air-gap mode: refuse every connection Headroom itself initiates — telemetry, update checks, license reporting, model/tokenizer/binary/dataset downloads, remote Kompress, OTLP and Langfuse export, Copilot auth, the subscription pollers, the OpenAI embedders, Headroom Cloud compression and the TLS diagnostics (`headroom doctor --network` reports them as skipped). Four things still work on purpose: forwarding your own requests to the upstream you configured, operator-configured local endpoints (the Ollama embedder), loopback health probes, and paths an `is_offline()` check already disables. Refusals surface as messages, not tracebacks. See the air-gap notes in `docs/metrics-technical-guide.md`. |
