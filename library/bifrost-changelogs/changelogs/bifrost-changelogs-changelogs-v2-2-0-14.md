---
title: "v2.2.0: 🐙 Closed GitHub Issues (cont. 9)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.0: 🐙 Closed GitHub Issues (cont. 9)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-13.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-15.md
---

# v2.2.0

> Source: https://docs.getbifrost.ai/changelogs/v2.2.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.0: 🐙 Closed GitHub Issues (cont. 9).

## 🐙 Closed GitHub Issues (cont. 9)

* fix: mid-conversation role: "system" messages are now inlined in place as <system-reminder> user turns for every model family on every converter that has a top-level system field: Bedrock Converse (Responses and Chat Completions), Gemini Chat Completions (systemInstruction), and the Anthropic wire shape used by DeepSeek, Fireworks and SGL. Previously only Claude on Bedrock/Anthropic inlined; everything else hoisted each reminder into the top-level system block. Claude Code appends a trailing <total_tokens> system reminder after every turn, so the hoisted block grew the front of the prompt each turn and prefix-based caches (Bedrock implicit caching for global.openai.gpt-5.6-luna on Converse, Gemini implicit caching, DeepSeek context caching) reported a full cache write and zero cache reads on every turn
* \[fix]: vLLM key selection resolves the requested alias through key.Aliases per key before comparing it with vllm_key_config.model_name, so a valid key is no longer rejected when the request used an alias; the same public alias can map to different physical model IDs across vLLM instances, and allow and block checks keep matching the original user-facing alias [@Constantine3](https://github.com/Constantine3)
* \[fix]: Gemini Responses requests keep top_k, frequency_penalty, presence_penalty, stop_sequences and media_resolution across retries and fallbacks. convertParamsToGenerationConfigResponses deleted those keys from ExtraParams while mapping them into generationConfig, and the conversion runs once per attempt on the same request, so every attempt after the first reached the provider without them; the outbound ExtraParams is now built through a filtered copy instead of mutating the request [@VictorRequenaMaisa](https://github.com/VictorRequenaMaisa)

## 🐙 Closed GitHub Issues (cont. 10)

* feat: wait_for_usage on custom_provider_config keeps the OpenAI-compatible chat and text completion read loops open past finish_reason until the trailing usage-only frame arrives, so a custom provider that also sets does_not_send_done_marker no longer synthesizes a zero-usage terminal chunk and records the request at zero tokens and zero cost. WaitForUsage is carried on BifrostContextKeyWaitForUsage with the same set-or-clear discipline as DoesNotSendDoneMarker, so it never leaks onto a fallback provider that did not declare it, and termination stays bounded by the usage chunk, two consecutive post-finish heartbeat comments, EOF, or stream_idle_timeout_in_seconds
* fix: ExtraFields.RawResponse now carries role-only, finish-only and usage-only SSE frames on the OpenAI-compatible chat stream. Those frames never entered the chunk-forwarding branch, so their bytes were discarded from the reconstructed raw_response, which made the captured audit trail irreconcilable against a provider invoice because the usage frame carries the token counts Bifrost bills from. A pendingRawFrames buffer accumulates them and drains onto the next forwarded chunk or the synthetic terminal chunk; the Responses-over-Chat fallback no longer stamps one upstream frame onto every derived event, and delta.refusal and delta.annotations are added to the forwarding predicate so refusals and streamed URL citations are no longer dropped entirely
