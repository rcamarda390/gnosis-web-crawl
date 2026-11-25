---
title: "Aperture configuration reference: grants (cont. 6)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: grants (cont. 6)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-10.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-12.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: grants (cont. 6).

## grants (cont. 6)

| Field                          | Type       | Description                                                                                                                                                                                                                                                                                                                          |
| ------------------------------ | ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| enable_chat_ui               | bool       | Legacy name for enable_portal. Existing configurations continue to work, but new configurations should use enable_portal.                                                                                                                                                                                                        |
| read_metrics                 | bool       | Grants access to the /metrics Prometheus endpoint.                                                                                                                                                                                                                                                                                 |
| set_cors                     | bool       | Enables CORS response header injection for this grant. Requires a non-empty cors_paths list.                                                                                                                                                                                                                                       |

## grants (cont. 7)

| Field                          | Type       | Description                                                                                                                                                                                                                                                                                                                          |
| ------------------------------ | ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| cors_paths                   | array      | URL path glob patterns that activate CORS headers (for example, ["/v1/", "/bedrock/"]). Uses the same glob syntax as models but applied to URL paths. An empty list disables CORS even when set_cors is true.                                                                                                            |
| Access-Control-Allow-Origin  | string     | Value for the Access-Control-Allow-Origin response header.                                                                                                                                                                                                                                                                         |
| Access-Control-Allow-Methods | string     | Value for the Access-Control-Allow-Methods response header.                                                                                                                                                                                                                                                                        |
