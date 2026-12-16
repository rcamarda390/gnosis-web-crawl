---
title: "v2.3.0: 🐞 Fixed (cont. 11)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: 🐞 Fixed (cont. 11)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-20.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-22.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: 🐞 Fixed (cont. 11).

## 🐞 Fixed (cont. 11)

* Vertex Interactions Passthrough and Video Polls - POST /genai_passthrough/v1beta/interactions is no longer refused on Gemini, Vertex keeps the v1beta1 version prefix that Interactions needs, and Veo video retrieve and download poll the region named in the operation instead of the key's region
* Embedding Raw Request Capture - Bedrock and Vertex embedding responses now include the raw request when raw request capture is on
* Mistral Streamed Text Arrays - Streamed Mistral content arrays are preserved and unsupported content parts are rejected instead of being garbled (thanks [@xujiantop-crypto](https://github.com/xujiantop-crypto)!)
* TypeSafe SDK Compatibility - TypeSafe decision requests that the official SDK accepts (null state, null instructions and descriptions) are forwarded, native extensions such as images are kept, upstream headers (x-typesafe-request-id, Retry-After) and error detail are forwarded, and /typesafe/v1/models calls the endpoint's own model list
* Model Listing Robustness - One unreachable provider no longer holds GET /v1/models until the request timeout (each poll is bounded and last-known catalog models are served), and paging through a listing that changes between pages no longer repeats or skips models (thanks [@novai42](https://github.com/novai42)!)
* GitHub Copilot Key Handling - Copilot keys using a GitHub App bundle can have an empty value, a 422 for a never-granted copilot_requests permission gets its own guidance, and masked secrets no longer fail format checks when editing a Copilot provider
* Mid-Stream Retry Logging - A stream error held back for a retry no longer closes the log row with the failed attempt's error or double-decrements the active-request gauge; plugins see exactly one terminal event

## 🐞 Fixed (cont. 12)

* Error Metrics Report the Real Status - Errors Bifrost raises itself (request conversion failures, empty or unparseable provider responses) are now labelled with the status the caller received (500 for internal faults, 400 for provider-attributed errors with no status and for provider/model auto-resolve failures) instead of status_code="unknown" on Prometheus, OTel, Datadog and Splunk, and error spans always carry http.response.status_code
* OTLP HTTP Metrics to https Endpoints - OTel push metrics over protocol: http to an https:// metrics_endpoint were silently sent as plaintext and dropped, because insecure (default true) forced plaintext. The endpoint scheme now picks the transport, and insecure only skips certificate verification
* Connector Export Gaps - Chat requests now export gen_ai.request.tools like Responses requests. Prometheus http_* series no longer disappear after a config reload, the telemetry plugin's own custom_labels are applied (unioned with client_config.prometheus_labels), a lone "*" in request_headers is no longer swapped for the stored value, and the plugins API reports a loaded plugin's runtime status instead of masking it as disabled
* Prometheus Metrics With Custom Labels - With both user_labels_enabled and custom labels configured, metrics no longer overwrite each other's label names, which made /metrics return 500 with duplicate label errors
* Prometheus Bills Cancelled Requests - Usage the provider already billed on cancelled or failed requests (for example a client disconnecting mid-stream) is now counted in Prometheus tokens and cost, matching logs and governance
* Complete Traces for Abandoned Requests - When a caller disconnects mid-request, the trace is now completed after the worker finishes, so cost, model and token attributes are exported, and a race that could crash the process when a span was released is gone
