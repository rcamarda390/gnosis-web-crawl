---
title: "v2.2.0: 🐞 Fixed (cont. 6)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.0: 🐞 Fixed (cont. 6)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-6.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-8.md
---

# v2.2.0

> Source: https://docs.getbifrost.ai/changelogs/v2.2.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.0: 🐞 Fixed (cont. 6).

## 🐞 Fixed (cont. 6)

* Gemini generationConfig Lost Across Retries - convertParamsToGenerationConfigResponses deleted top_k, frequency_penalty, presence_penalty, stop_sequences and media_resolution from ExtraParams while mapping them into generationConfig, and that conversion runs once per attempt on the same request, so every retry or fallback after the first was sent without them. On Vertex the only visible signal was promptTokenCount halving on retried requests, making the downgrade silent (thanks [@VictorRequenaMaisa](https://github.com/VictorRequenaMaisa)!)
* MCP Tool Schema Property Order - MCP tool schemas keep one property and $defs order across tool syncs, so prompt caching is not invalidated by reordering alone (thanks [@dougcalobrisi](https://github.com/dougcalobrisi)!)
* vLLM Alias Resolution During Key Selection - The generic allow and block lists correctly evaluated the user-facing alias, but vLLM key selection compared each key's physical model_name against the unresolved alias and rejected valid keys. The alias is now resolved per key before that comparison, so the same public alias can map to different physical model IDs across vLLM instances, while allow and block checks keep matching the original alias. Allowed Models, Blocked Models and Deployments/Aliases are now exposed on the vLLM key form (thanks [@Constantine3](https://github.com/Constantine3)!)
* opencode-zen Responses Routing - opencode-zen Responses calls are routed through /v1/chat/completions, which its upstream serves, instead of /v1/responses, which it does not (thanks [@miguelchico](https://github.com/miguelchico)!)
* DeepSeek max_completion_tokens Ignored - DeepSeek's chat-completions endpoint only recognizes the legacy max_tokens field and silently ignores max_completion_tokens, so the limit had no effect. The field is now remapped on the wire, matching the behaviour already in place for Opencode and Ollama

## 🐞 Fixed (cont. 7)

* Anthropic Server Tools on Third-Party Endpoints - Fireworks' Anthropic-compatible endpoint returns 400 when a request includes Anthropic server tools such as web_search_20250305, because those run on Anthropic-operated infrastructure that does not exist on third-party hosts; clients whose built-in web search is always on hit this on every request. Unsupported server tools are now dropped before the request leaves Bifrost, the caller's function tools are kept, and the drops are reported on DroppedUnsupportedTools instead of failing the call. The same applies to vLLM and SGLang
* Bedrock Guardrail Headers - Bedrock's OpenAI-compatible endpoints apply guardrails through request headers rather than the guardrailConfig body field Converse uses, so a configured guardrail was silently ignored there. guardrailIdentifier, guardrailVersion and trace are now mapped to the X-Amzn-Bedrock-Guardrail* headers on both chat completions and responses, streaming and non-streaming, and the key is consumed so it is not also emitted into the body. A half-formed config with only one of identifier or version is left untouched rather than sent
* Responses SSE item: null - Responses stream events that carry no item payload no longer serialize "item": null, which strict OpenAI Responses clients reject as an invalid frame, breaking streamed /v1/responses usage (thanks [@ReStranger](https://github.com/ReStranger)!)
* Responses action String Decode - image_generation_call items where OpenAI emits action as a bare JSON string failed to decode, because UnmarshalJSON immediately peeked at a .type field that cannot be read from a string. That silently dropped the response.output_item.done and response.completed events carrying the image, leaving the stream without a terminal event and surfacing as a bogus "provider closed the stream" truncation error. The completed item also keeps the generation settings OpenAI echoes back
