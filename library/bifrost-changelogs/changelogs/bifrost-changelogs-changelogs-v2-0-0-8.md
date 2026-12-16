---
title: "v2.0.0: 🐞 Fixed (cont. 5)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.0.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.0.0: 🐞 Fixed (cont. 5)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-7.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-0-0-9.md
---

# v2.0.0

> Source: https://docs.getbifrost.ai/changelogs/v2.0.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.0.0: 🐞 Fixed (cont. 5).

## 🐞 Fixed (cont. 5)

* MCP Inline-Auth Links - Warn callers not to truncate the #t= temp-token fragment (thanks [@MarcusPeng](https://github.com/MarcusPeng)!)
* Gemini Fixes - Web search options map to Google Search grounding, file upload MIME types preserved, and video reference fields map to instances (thanks [@vojthor](https://github.com/vojthor)!)
* OpenAI Parameters - Honor service tier in chat completion and cap max reasoning effort
* Anthropic Costing - Correct inference geo cost and cache rate for fast mode
* SecretVar Parsing - Parse SecretVar JSON with ref/env_var fields even when value is absent
* Telemetry - Forward request id and trace id, reduce metrics cardinality explosion risk, and send status codes on OTEL metrics
* Dashboard - Preserve active time period when applying dimension filters, adjust bucket size thresholds for month-range durations, show user popover with preferred_username fallback, filter provider-level keys from the prompt manager selector (thanks [@rlex](https://github.com/rlex)!), skip password validation for redacted credentials, and improve ModelMultiselect empty and error states
* API Key Provider Selection - Fixed provider selection for API keys
* Azure Auth Headers - Pass Azure auth headers in helpers
* Stream Delta Schema - Added ExtraContent to ChatStreamResponseChoiceDelta (thanks [@nghodkicisco](https://github.com/nghodkicisco)!)
* API Auth Bypass - Stopped /api/devices bypassing auth via the /api/dev prefix
* Bedrock Error Types - Surface the AWS exception type (X-Amzn-Errortype) on non-streaming Bedrock error responses instead of dropping it

## 🔧 Maintenance

* Hot-Path Performance - Cached serialization for shared MCP tools, a direct OrderedMap JSON writer, bulk span attribute writes with cached span pointers, reusable worker delivery timers, retained span attribute maps, generation-stamped memoization of GetProvidersForModel and GetModelsForProvider via the new gencache package, sonic-based JSON responses, and a plugin-log existence check before draining
* Go Toolchain - Modules build with Go 1.26.6 and the Nix flake pins 1.26.7
* Dependency Upgrades - Dependabot updates across all modules, newman 6.2.2 with pinned transitive overrides, module path fixes and openai_config referenced from every provider config schema
* Test Coverage - vLLM instances provisioned on RunPod in the release pipeline, Runware harness coverage including /v1/images/edits and /v1/videos, batch and pricing-override lifecycle harness cases, an Anthropic message_start usage regression test, LangChain rerank and embedding integration tests, and e2e fixes for dashboard auth, budget reset and MCP state
* Documentation - v2.0.0 migration guide with the governance namespace mapping and a v1.5.x downgrade guide for prerelease3 deployments, v2.0.0 availability callouts, routing API namespace docs, Bedrock application inference profiles, Splunk connector docs, config.schema.json and Datadog env var reference fixes, and Discord badge fixes (thanks [@Swpn0neel](https://github.com/Swpn0neel)!)
* Helm - Chart releases v2.1.35 and v2.1.36
* Governance Route Families - Editions can override governance route families

## 🗄️ Database Migrations

All migrations below are new relative to v1.6.11. Deployments on an older v1.6.x release should also review the intermediate v1.6.x changelogs.

configstore:
