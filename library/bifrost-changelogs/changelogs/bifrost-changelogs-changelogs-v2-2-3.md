---
title: "v2.2.3"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.3.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.3."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-3-2.md
---

# v2.2.3

> Source: https://docs.getbifrost.ai/changelogs/v2.2.3.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.3.

> v2.2.3 changelog - 2026-09-24

> [tab] NPX
>
> ```bash theme={null}
> npx -y @maximhq/bifrost --transport-version v2.2.3
> ```

> [tab] Docker
>
> ```bash theme={null}
> docker pull maximhq/bifrost:v2.2.3
> docker run -p 8080:8080 maximhq/bifrost:v2.2.3
> ```

Bifrost(HTTP)

2.2.3

## ✨ Features

* Pinned Keys on Routing Fallbacks - Each routing-rule fallback can pin a provider key via key_id, or provider_key_name in config.json. The UI rule editor lets you pick or clear a key per fallback. Unpinned fallbacks keep the legacy provider/model string, so existing rules keep their config hash
  \[!WARNING] Rolling back to a version before 2.2.3 with a pinned fallback in place disables routing rules. See [Routing Stops Working After a Downgrade](by-subject/bifrost/providers/bifrost-providers-routing-rules.md) before downgrading.
* OpenAI Async Tool Execution - The async flag on Responses tools and tool calls, output_schema on function tools and tunnel_id on MCP tools are now forwarded to OpenAI. async is stripped for models without support, and the datasheet supports_async_tools field can override this
* GPT-6 Prompt Cache Breakpoints - Prompt-cache breakpoints now cover the GPT-6 family on OpenAI, Azure, Bedrock and Bedrock Mantle. The datasheet supports_prompt_cache_breakpoint field can override this
* GPT-6 Sol and Luna Reasoning Off - reasoning.effort: "none" is forwarded for gpt-6-sol and gpt-6-luna. Other GPT-6 models keep reasoning on

## 🐞 Fixed

* OpenAI Sampling Parameters on Reasoning Models - temperature, top_logprobs and logprobs are now stripped alongside top_p on chat and Responses when the model and effort do not support them. An omitted reasoning.effort now counts as none only for models that default to no reasoning
* Responses API Wire Shapes - Structured MCP tool-call errors, object-form conversation, array-form MCP allowed_tools, approval_request_id on MCP approval responses, and in/nin file search filters now decode and re-encode correctly
  \[!WARNING] Go SDK callers: ResponsesMCPApprovalResponse.ApprovalResponseID is now ApprovalRequestID, the message type is now mcp_approval_response, and ResponsesToolMessage.Error and ResponsesParameters.Conversation are now union types, where they used to be *string.
* OpenRouter Anthropic Cache Breakpoints - Anthropic models routed through OpenRouter now keep their cache_control breakpoints, based on the model capability
* Session Affinity with Pinned Keys - When session affinity reorders the chain, a routing rule's key pin now moves with its provider, so the pinned key is never looked up under the wrong provider
* Session Affinity Route Matching - A session's route is now matched on provider and model together. Bindings the request followed into a failure are dropped
* Databricks Gemini System Prompts - Multiple system and developer messages are merged into one for Gemini models hosted on Databricks, which reject more than one system prompt
* Bedrock Encrypted Reasoning Replay - Bedrock's "encrypted reasoning was created for a different account or model" error now triggers the strip-and-retry path for unverifiable reasoning
* Decisions on Bedrock Mantle - Decision emulation now sends tool_choice: "auto" for gpt-oss models on Bedrock Mantle, which reject "required". Leaked parameter tags with surrounding whitespace are now recovered
* Gemini Transcription Usage - Usage is reported even when the transcript is empty

## 🐞 Fixed (cont. 1)

* Routing Rule Enabled State - Syncing or updating a routing rule that omits enabled keeps the stored value, where it used to write NULL
* Telemetry User Labels Toggle - user_labels_enabled is now saved with the telemetry config
