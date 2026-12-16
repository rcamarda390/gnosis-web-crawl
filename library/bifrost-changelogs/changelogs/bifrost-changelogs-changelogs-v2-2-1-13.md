---
title: "v2.2.1: 🐙 Closed GitHub Issues (cont. 19)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.1.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.1: 🐙 Closed GitHub Issues (cont. 19)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1-12.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-1-14.md
---

# v2.2.1

> Source: https://docs.getbifrost.ai/changelogs/v2.2.1.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.1: 🐙 Closed GitHub Issues (cont. 19).

## 🐙 Closed GitHub Issues (cont. 19)

* feat: use_openai_endpoints on Bedrock keys and aliases routes chat completions and responses through Bedrock's OpenAI-compatible /openai/v1 endpoints instead of Converse, for models that support them, mirroring the existing use_anthropic_endpoints pattern. It is opt-in by design: Converse carries Bedrock Guardrails, performanceConfig and requestMetadata that the OpenAI-compatible surface silently ignores, so diverting automatically could stop a guardrail from being enforced with no visible error. ResolveUseOpenAIEndpoints gives the alias value precedence over the key, and the narrow runtimeServesResponses check is replaced by a general runtimeServesOpenAIAPI that takes a BedrockAPI discriminator; chat completions, streaming and non-streaming, gained the runtime path that previously existed only for Responses
* fix: Bedrock runtime models that serve the Responses API are routed to it through a dedicated surface resolver rather than falling back to Converse
* fix: Bedrock Converse document blocks always ship their content base64-encoded through source.bytes, never through source.text, which Converse rejects unless citations are explicitly enabled. Plain text formats (text/plain, text/markdown, text/csv, text/html) previously took the text branch and failed with DocumentSource must set one of the following keys: bytes, s3Location; the branch is removed for data URLs, percent-encoded payloads and the non-data-URL file_data path alike

## 🐙 Closed GitHub Issues (cont. 20)

* fix: the Bedrock Mantle base path is resolved from the model capabilities datasheet instead of hard-coded string matching in two packages. Mantle serves each model on exactly one of v1 or openai/v1 and returns a 400 on the other, and the previous matching covered only generations up to GPT-5 and Gemma 4, so GPT-6 and any future closed-generation model silently fell through to the wrong path. ResolveBedrockMantleBasePath applies family-name detection as a fallback and defers to the new BedrockMantleBasePath field on ModelCapabilities, so a new generation needs a datasheet row rather than a code change
* fix: image_generation_call items where OpenAI emits action as a bare JSON string, such as "generate", decode correctly. ResponsesToolMessageActionStruct.UnmarshalJSON immediately peeked at a .type field, which cannot be read from a JSON string, so the whole decode failed with failed to peek at type field; that silently dropped the response.output_item.done and response.completed events carrying the image, leaving the stream without a terminal event and surfacing as a bogus provider closed the stream truncation error. The action is now tried as a bare string before falling back to the object type-peek, and ResponsesImageGenerationCall keeps the background, output_format, quality, revised_prompt and size settings OpenAI echoes back on completed items

Framework

1.7.1
