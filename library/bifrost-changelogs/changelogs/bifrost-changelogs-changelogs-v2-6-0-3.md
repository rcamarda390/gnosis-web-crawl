---
title: "v2.6.0: ✨ Features (cont. 3)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.6.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.6.0: ✨ Features (cont. 3)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0-2.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0-4.md
---

# v2.6.0

> Source: https://docs.getbifrost.ai/changelogs/v2.6.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.6.0: ✨ Features (cont. 3).

## ✨ Features (cont. 3)

* Gemini Decisions - Gemini decision models (gemini-decision-*) serve /v1/decisions natively, and a new input_file part carries PDFs, audio and video. Empty or mistyped input is rejected before the call (thanks [@Xytronix](https://github.com/Xytronix)!)
* Regex Key Aliases - A key alias can be a regex: pattern over the requested model, with a model_id template that reuses its capture groups (for example regex:(claude-.*) → global.anthropic.$1), so one row aliases a whole model family. The model catalog resolves pattern aliases, and the key deployments table shows pattern rows
* Datasheet Overrides - Model pricing and capabilities can be edited from a datasheet editor under Models, through new override endpoints or datasheet_overrides in config.json. Overrides are stored separately and survive every upstream datasheet sync
* Usage Estimates for Cancelled Streams - A chat, text or Responses stream that is cancelled or times out has its missing usage estimated with a tokenizer from the output already received, and priced like reported usage. Estimated fields are marked in usage.estimation, and provider-reported fields are never replaced
* Bedrock Native Structured Output - Bedrock Converse sends json_schema response formats through native outputConfig for models that support it, and falls back to the synthetic tool for other models, for schemas Claude cannot accept, and once more if Bedrock rejects the native schema. The supports_native_structured_output datasheet field overrides the default per model
* Custom Tools on Every Provider - Custom (freeform) tools such as Codex's apply_patch are sent as function tools to every model without native custom tool support, and the model's calls come back to the client as custom tool calls on both Chat Completions and Responses, streaming included. Models marked supports_custom_tools keep the native form

## ✨ Features (cont. 4)

* Codex WebSocket Through ChatGPT Sign-In - /chatgpt_passthrough/backend-api/codex/responses accepts the WebSocket Codex opens with supports_websockets = true and relays it to ChatGPT with the caller's ChatGPT token. Each turn is checked against the virtual key and logged and billed like a turn sent over HTTP. A request without a ChatGPT token gets a 426, which moves Codex to HTTP right away. The Codex model picker lists only the models the caller's virtual key allows
* MCP Gateway Settings - slug_code_mode turns Code Mode on or off for one client's /mcp/<slug> endpoint only. mcp_client_metadata_url lets Bifrost present a self-hosted Client ID Metadata Document when upstream authorization servers cannot reach it. mcp_server_max_protocol_version caps the MCP protocol version Bifrost's own /mcp serves, applied without a restart
* Configurable OpenAPI MCP Spec Size - The OpenAPI MCP spec size limit rises from 5 MiB to 32 MiB by default and is set with mcp_openapi_max_spec_mb (up to 256)
* MCP Logs Dashboard - MCP logs show a metric strip with sparklines and previous-period trends, a latency histogram and cancelled counts, readable error cards with formatted upstream JSON, and user, team and customer filters
* Stop Reason Column - The logs table has an optional stop reason column (thanks [@Constantine3](https://github.com/Constantine3)!)
* Trace Dimensions on Child Spans - An OTEL profile with apply_trace_dimensions_to_child_spans set merges the request's x-bf-dim-* dimensions onto every exported span (LLM call, plugin, retry, fallback, MCP tool), not only the root HTTP span. Span attributes win on conflict, and path, method and keys in reserved attribute namespaces (gen_ai., http., bifrost., ...) are skipped (thanks [@devin-williams](https://github.com/devin-williams)!)
* Provider Queue Wait Metric - New bifrost_provider_queue_wait_seconds histogram records how long an attempt waits for a provider worker
