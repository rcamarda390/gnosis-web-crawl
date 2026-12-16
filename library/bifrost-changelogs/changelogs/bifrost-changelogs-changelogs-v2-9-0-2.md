---
title: "v2.9.0: 🐞 Fixed"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.9.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.9.0: 🐞 Fixed."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-9-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-9-0-3.md
---

# v2.9.0

> Source: https://docs.getbifrost.ai/changelogs/v2.9.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.9.0: 🐞 Fixed.

## 🐞 Fixed

* Codex Subagents on Gemini and Claude - Codex multi-agent subagents no longer spawn with no task when the parent runs on Gemini or Claude. encrypted_function_args is sent only to OpenAI. Other Responses-compatible providers no longer receive it in replayed history.
* Gemini Tool-Call Stop Reason - A Gemini or Vertex turn that ends on a function call now reports tool_calls instead of stop. /anthropic answers tool_use instead of end_turn for these turns.
* Gemini CLI on /genai - Native Gemini clients now get the bare function call ID. The thought signature goes only in thoughtSignature. This stops Gemini CLI from crashing with ENAMETOOLONG.
* Gemini Video Clip Offsets - /genai requests with a YouTube fileData part and videoMetadata clip offsets no longer fail. Duration strings such as "60s" decode correctly. Vertex no longer tries to download YouTube URLs. The clip range and frame rate survive conversion through a new provider-neutral video_metadata field.
* Databricks Gemini Thought Signatures - Thought signatures that Gemini 3 endpoints on Databricks return on function calls are now kept and sent back. The next turn no longer fails with a 400 "missing a thought\_signature" error.
* vLLM Replayed Reasoning - Replayed assistant reasoning is sent to vLLM and vLLM-based custom providers under the accepted reasoning key instead of reasoning_content, which vLLM rejects.
* Provider-Failed Streams Billed - A stream that the provider itself fails is no longer billed for the usage it reported earlier in the stream. Partial usage is billed only when Bifrost ended the stream.
* Azure Voice Live Avatar Billing - Realtime avatar time is now metered and priced per second, with a separate rate for custom avatars (output_cost_per_avatar_second, output_cost_per_custom_avatar_second). Avatar time used to bill at \$0.

## 🐞 Fixed (cont. 1)

* Long Relay Job IDs - Relay job IDs longer than 160 bytes are no longer refused. Such jobs used to be charged as ordinary calls and never followed. The Postgres columns that store job IDs are now text.
* Stuck Relay Jobs - A job whose settle context ended mid-way now releases its claim right away instead of staying in processing until the claim TTL expired.
* Multi-Team and Multi-Customer Routing Rules - Team-scoped and customer-scoped routing rules and model routers now match every team and every customer a request belongs to, not only the primary one.
* Azure Blob Metadata Names - Object tag keys with hyphens, dots or a leading digit are converted to valid Azure metadata names, so log uploads to Azure Blob Storage no longer fail.

## 🗄️ Database Migrations

> [!WARNING]
>
> This release changes the log tables. logs_add_object_store_id_column adds object_store_id to logs, mcp_tool_logs, agent_logs and relay_logs. logs_add_safeguards_column adds safeguards to logs. relay_logs_widen_job_id widens relay_logs.job_id. Bifrost handles concurrent access on the application side, but on large log tables these changes still take locks and add load. Deploy during a low-traffic window.
