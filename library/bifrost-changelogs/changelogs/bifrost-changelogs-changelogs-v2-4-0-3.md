---
title: "v2.4.0: ✨ Features (cont. 3)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.4.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.4.0: ✨ Features (cont. 3)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0-2.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-4-0-4.md
---

# v2.4.0

> Source: https://docs.getbifrost.ai/changelogs/v2.4.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.4.0: ✨ Features (cont. 3).

## ✨ Features (cont. 3)

* Codex with ChatGPT Sign-In - /chatgpt_passthrough forwards GET /backend-api/codex/models, so Codex signed in with ChatGPT runs through Bifrost with the virtual key in x-bf-vk. The model list skips the virtual key's model allowlist because it runs no model, and each responses turn is still checked. Only a token ChatGPT issued is forwarded, and the served service_tier is recorded in passthrough logs
* Vertex OpenAI-Format Endpoints - A Vertex alias can point at a custom Vertex endpoint (vLLM or another container) that accepts OpenAI chat completions, through vertex_endpoint with raw_predict or predict, and non-chat operations are no longer refused on those aliases
* Azure Blob Storage - Log payload and skills-file storage on Azure Blob with default Azure identity or connection-string authentication, JSON/gzip and Parquet support, and config-file configuration. Structured environment and vault references can omit value (thanks [@CallumWayve](https://github.com/CallumWayve)!)
* Log CSV Export - The Logs page exports the filtered logs to CSV (thanks [@Shashank2985](https://github.com/Shashank2985)!)
* Fallback Chain in Log Details - Log details show a banner and timeline for the fallback chain a request went through
* Hide the Setup Checklist - A new disable_onboarding flag hides the setup checklist on stateless and provider-less deployments
* Developer Role and Mid-Conversation System Messages - Models whose datasheet row sets supports_developer_role to false get developer messages as system, and system messages after the opening run are folded in for models that reject them
* Gemini 4 Thinking Level - A thinking budget sent to Gemini 4 models becomes thinkingLevel (up to 1024 is low, up to 8192 is medium, anything larger is high), since these models refuse thinkingBudget
* Gemini Long-Decode Continuation - Gemini hops that end with finishReason: CONTINUATION carry their continuationToken, so clients can request the next hop

## ✨ Features (cont. 4)

* Fireworks disable\_store - Fireworks Responses requests honour disable_store
* Databricks List Models - /v1/models?provider=databricks lists the key's configured models and aliases instead of returning nothing
* Model Creation Time - The model catalog keeps the creation time each provider reports for a model
* Realtime Metadata - Plugins can carry opted-in HTTP metadata into native realtime turns and Live billing units
* ClickHouse User Agent Mappings - The ClickHouse log store gets the user agent mappings table the SQL stores already have
* Bedrock Tool Strict Mode - strict on a tool reaches Converse toolSpec.strict for Claude on Bedrock
* Tracing Hooks - HoldTraceFlush delays trace export until background writers such as post-delivery guardrails finish, and SetSpanStartTime lets a span opened after its work shows the work's real duration
