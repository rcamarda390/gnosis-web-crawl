---
title: "v2.2.1: 🐙 Closed GitHub Issues (cont. 17)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.1.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.1: 🐙 Closed GitHub Issues (cont. 17)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1-11.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1-13.md
---

# v2.2.1

> Source: https://docs.getbifrost.ai/changelogs/v2.2.1.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.1: 🐙 Closed GitHub Issues (cont. 17).

## 🐙 Closed GitHub Issues (cont. 17)

* feat: SecretVar.RedactedIfSecret() returns a plain clone when the value is a literal and delegates to Redacted() when it is env-var or vault-backed, so regions and service URLs (Azure endpoint, Vertex/Bedrock/Bedrock Mantle region, vLLM/Ollama/SGL/Databricks URL, MCP connection string) are readable in the UI instead of being masked as if they were credentials. It always returns a fresh pointer, so the redacted copy never aliases the live config, and it replaces the ad-hoc IsFromSecret() guard blocks that tried to replicate this inline
* feat: GA realtime transcription is served for OpenAI and Azure over both WebSocket and WebRTC with normal Bifrost authentication, routing, governance, guardrails, logging and transcription-aware pricing. Unlike a normal realtime session, which names its routing model in the connect URL, a GA transcription session carries only intent=transcription and delivers the model later in session.update under audio.input.transcription.model (or in the initial multipart /v1/realtime/calls request on WebRTC), so routing now resolves from the nested transcription model while realtime connection and turn semantics are preserved
* fix: Claude Code replaying a prior assistant message through POST /anthropic/v1/messages at a Bedrock Mantle model is no longer rejected with hundreds of validation errors. The Bedrock-grouped ingress converter tagged user and system input text as output_text, though only input_text is valid on input messages, and omitted the required status on replayed assistant output messages, so Mantle's strict OpenAI-compatible validator refused the whole request. Replayed assistant messages now carry Status: "completed" and input text blocks are tagged input_text. Bedrock requests with no explicit max_tokens also populate it from the model's known capacity instead of truncating silently on large context windows

## 🐙 Closed GitHub Issues (cont. 18)

* fix: Anthropic server tools such as web_search_20250305 are stripped before a request reaches Fireworks, vLLM or SGLang on their Anthropic-compatible endpoints, which return 400 for tools executed by Anthropic-operated infrastructure that does not exist on third-party hosts; clients whose built-in web search is always on, such as Codex, hit this on every request. ProviderFeatures entries for Fireworks, VLLM and SGL declare all server-tool flags off so the existing validators strip them, StripUnsupportedServerToolsFromRawBody mirrors that on the raw-body passthrough path, the caller's function tools are kept, and the drops are reported on the response's DroppedUnsupportedTools instead of failing the call
* fix: guardrailConfig reaches Bedrock's OpenAI-compatible chat/completions and responses surfaces, streaming and non-streaming, which apply guardrails through request headers rather than the body field Converse uses, so a configured guardrail was previously ignored there with no error. withGuardrailHeaders maps guardrailIdentifier, guardrailVersion and optional trace to X-Amzn-Bedrock-GuardrailIdentifier, X-Amzn-Bedrock-GuardrailVersion and X-Amzn-Bedrock-Trace, then deletes the key from ExtraParams so it is not also emitted into the body. A half-formed config with only one of identifier or version is left untouched rather than sent, since both are required upstream, and the base header map is cloned rather than mutated
