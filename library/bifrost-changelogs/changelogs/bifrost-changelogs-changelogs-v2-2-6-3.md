---
title: "v2.2.6: 🗄️ Database Migrations"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.6.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.6: 🗄️ Database Migrations."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-6.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-6-2.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-6-4.md
---

# v2.2.6

> Source: https://docs.getbifrost.ai/changelogs/v2.2.6.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.6: 🗄️ Database Migrations.

## 🗄️ Database Migrations

* No new database migrations in this release.

Core

1.11.2

* \[fix]: Claude tool-call arguments stream incrementally on Bedrock and Vertex. Without fine-grained tool streaming Claude emits tool input one complete JSON value at a time, so a long argument (a Write call's content) arrived as one burst after minutes of silence and Claude Code aborted with "Stream idle timeout - no chunks received". Claude Code only opts in (eager\_input\_streaming) when it talks to Bedrock or Vertex directly, and sends nothing to a gateway, so Bifrost now defaults eager\_input\_streaming on custom tools that leave it unset for every Claude model on Vertex and for Sonnet 4.6, Sonnet 5+, Opus 4.7+ and Fable on Bedrock, keeping an explicit false. Bedrock Converse, which has no per-tool slot and whose edge drops the outer anthropic-beta header, now carries fine-grained-tool-streaming-2025-05-14 in additionalModelRequestFields.anthropic\_beta; the Bedrock invoke ingress keeps eager\_input\_streaming and the legacy anthropic\_beta opt-in instead of dropping them [@akshaydeo](https://github.com/akshaydeo)
* fix: translate Anthropic cache\_control markers on tool results into prompt\_cache\_breakpoint for gpt-5.6+ on OpenAI, Azure, Bedrock and Bedrock Mantle, on both Chat Completions and Responses; Responses also marks input\_image and input\_file parts, and at most four breakpoints are kept (the latest ones)
* fix: cap the zstd decoder window at 100 MiB so an oversized frame header is rejected before any allocation
  > [!WARNING]
  >
  > zstd-compressed bodies whose frame header asks for a window above 100 MiB are now rejected.
* fix: mask env/vault-resolved values in provider alias configs and Bedrock endpoint overrides when they are redacted for API responses

## 🗄️ Database Migrations (cont. 1)

* \[fix]: Anthropic per-message effort is carried end to end. An effort-only role:"system" message (content: [] with output_config.effort) was dropped on ingress, so a per-turn effort override never reached Anthropic. AnthropicMessage and the neutral ResponsesMessage now carry the per-message output_config, Anthropic direct re-emits it on Fable 5.1, Opus 5+ and Sonnet 5.5 with the mid-conversation-output-config-2026-07-01 beta injected, and other models and the OpenAI-shaped egress drop it fail-soft [@akshaydeo](https://github.com/akshaydeo)
* \[fix]: Per-message output_config is stripped wherever per-message effort is unsupported. Claude Code 2.1.285 sends output_config on a text-bearing role:"system" message, and the raw passthrough forwarded it to Vertex, which rejected it with messages.1.output_config: Extra inputs are not permitted. The raw-body strip now removes messages[].output_config off Anthropic direct and on models without per-turn effort (Vertex, Bedrock invoke, Bedrock Mantle, Azure, DeepSeek, Fireworks, vLLM, SGL), keep the message text and the top-level output_config.effort, and drop effort-only system messages whole [@akshaydeo](https://github.com/akshaydeo)
* \[feat]: Per-message effort support is datasheet-overridable via supports_mid_conversation_output_config (ModelCapabilities.SupportsMidConvOutputConfig). A record set for a (provider, model) pair decides the raw-body strip, the conversion and the beta injection. Without a record the hardcoded gate applies (Anthropic direct on the documented models) [@akshaydeo](https://github.com/akshaydeo)
