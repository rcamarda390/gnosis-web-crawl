---
title: "v2.3.0: ✨ Features (cont. 11)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: ✨ Features (cont. 11)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-6.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-8.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: ✨ Features (cont. 11).

## ✨ Features (cont. 11)

* Passthrough Route Hardening - Passthrough routes (/openai_passthrough, /anthropic_passthrough, /azure_passthrough, /genai_passthrough and siblings) now forward only POST requests to a fixed allowlist of inference paths per provider (chat, completions, responses, embeddings, moderations, audio, images, generateContent, countTokens, predict and similar). Paths that could change the upstream host (not rooted, //, userinfo @, schemes, backslashes, .., control characters, percent-encoded forms included) are refused, the final URL must stay on the provider's host, and x-model-provider can only confirm the route's provider. The model is read strictly from the JSON body, and governance checks every model a body names, including each task of a Runware task array
* Management API Refuses Unlisted Browser Origins - While dashboard auth is disabled or unconfigured, and on deployments with config_store.enabled: false, browser requests to /api/* (and /ws and /metrics without a config store) from an origin that is not localhost, the gateway's own origin, or listed in client.allowed_origins (patterns such as https://*.example.com work, a bare * does not count) now return 403. Requests without an Origin header (CLI, SDKs), whitelisted routes and inference routes are unchanged, and enabling dashboard auth lifts the auth-off check

## ✨ Features (cont. 12)

* Real Auth Required for Secret References and Private Targets - Requests admitted only because dashboard auth is off now get 403 when they: use env./vault. references in MCP client credential fields (headers, connection string, OAuth, token exchange, TLS) on POST /api/mcp/client or PUT /api/mcp/client/{id}; create, re-point or redeliver to a webhook endpoint with allow_private_network; set an outbound endpoint (collector_url, metrics_endpoint, push_gateway_url, endpoint, url, base_url) or any env./vault. reference on a built-in plugin (OTEL, telemetry); set, change or remove a Vertex key's vertex_key_config.auth_credentials (the JSON names the hosts the Google client dials); or delete MCP tool logs via DELETE /api/mcp-logs. config.json provisioning is not affected (thanks [@xujiantop-crypto](https://github.com/xujiantop-crypto)!)
* Auth Config Changes Need Proof of Control - When an admin account exists but dashboard auth is switched off, re-enabling auth or replacing the admin username or password through PUT /api/config now requires current_password (the stored admin password) or a valid setup_token in the request. The Security page asks for the current password in that case
* Request Decompression Limits - Compressed request bodies may now expand to at most 100 times their compressed size (1 MiB floor, client.max_request_body_size_mb ceiling), and a process-wide in-flight budget of four times the body cap bounds buffered decompression. The budget is charged for bytes actually inflated, so ordinary concurrent gzip traffic is not refused
