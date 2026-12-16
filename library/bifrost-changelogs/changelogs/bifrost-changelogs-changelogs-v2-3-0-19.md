---
title: "v2.3.0: 🐞 Fixed (cont. 7)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.0: 🐞 Fixed (cont. 7)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-18.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-3-0-20.md
---

# v2.3.0

> Source: https://docs.getbifrost.ai/changelogs/v2.3.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.0: 🐞 Fixed (cont. 7).

## 🐞 Fixed (cont. 7)

* reasoning.summary Dropped Where Unsupported - Models whose datasheet sets the condensed-reasoning capability to false (for example Fireworks models on Azure) now have only reasoning.summary dropped by compat, keeping reasoning effort, instead of returning 400
* Mirrored Reasoning Effort Accepted - Requests carrying both reasoning_effort and reasoning.effort with the same value (ai-sdk clients such as ZCode) are accepted instead of failing with 400; only conflicting values are rejected (thanks [@Daltonganger](https://github.com/Daltonganger)!)
* DeepSeek Structured Output - response_format of type json_schema sent to DeepSeek is now downgraded to json_object with the schema passed in a system message, instead of failing with DeepSeek's 400
* Kimi and DeepSeek Tool Schemas - moonshotai.kimi-k3 on Bedrock no longer fails on tool schemas with string format values outside its allowlist (such as format: byte), and the schema rewrite now also runs on /v1/chat/completions
* Claude Tool Schemas on Bedrock Converse - Claude tools whose input_schema has a root oneOf/anyOf/allOf (such as Codex's automation_update) are now flattened on Bedrock Converse as on Anthropic direct; schemas beyond the normalizer's limits fail with 400 instead of reaching Bedrock
* Bedrock Guardrails Selective Evaluation - Converse guardContent blocks in messages and system prompts are no longer dropped, so guardrails evaluate only the marked content, and guardrailConfig.tagSuffix (validated, 1 to 20 alphanumeric) is supported for inline guard tags across Converse, InvokeModel, their streaming variants, chat completions and Responses. InvokeModel ingress also reads the X-Amzn-Bedrock-Guardrail* headers
* Bedrock Document Cache Points - A file content block with cache_control on Bedrock Converse now emits its cachePoint, so cached documents are no longer billed as fresh input on every request

## 🐞 Fixed (cont. 8)

* Bedrock Converse Reasoning Replay - Reasoning from OpenAI and Azure models reaches the upstream again when a Converse client replays it (including redactedContent), with the original reasoning item ID kept, and a store boolean in additionalModelRequestFields now reaches Responses targets. A chat-to-Responses conversion also reuses the reasoning item id paired with its encrypted token instead of minting a new one that upstream rejects
* Claude Thinking Order on Bare Model IDs - Signed thinking blocks keep their original position for bare Claude IDs (such as claude-sonnet-4-5) that governance later routes to Bedrock, fixing thinking blocks in the latest assistant message cannot be modified
* Safeguard Verdicts in Streams - safeguard_results in the final message_delta from Bedrock and Anthropic now reach Claude Code on the /anthropic route inside delta, so its auto-mode classifier keeps working through Bifrost
* Claude Code Billing Header with Per-Message Effort - The x-anthropic-billing-header system line Claude Code sends is found and stripped again when an effort-only system message comes first, so guardrails no longer evaluate it and non-Anthropic fallbacks no longer receive it as prompt text; Anthropic attempts get it restored in place
* Mid-Conversation Tool Changes - Anthropic tool_addition and tool_removal blocks on system messages and tool_changes on replayed compaction blocks are now carried through to Anthropic, streaming included, instead of being silently dropped
* Computer-Use and Anthropic Server Tool Conversion - Batched actions arrays on computer_call items (gpt-6.1-sol and newer) are kept and split into one Anthropic tool_use per action, OpenAI's geometry-less computer tool maps to Anthropic's computer toolset, and cache_control on Anthropic server tools is no longer dropped
