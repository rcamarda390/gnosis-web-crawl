---
title: "v2.2.0: 🐞 Fixed (cont. 4)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.0: 🐞 Fixed (cont. 4)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-5.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-7.md
---

# v2.2.0

> Source: https://docs.getbifrost.ai/changelogs/v2.2.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.0: 🐞 Fixed (cont. 4).

## 🐞 Fixed (cont. 4)

* Bedrock Duplicate Document Names - Every untitled document block was given the literal default name document, and Converse rejects duplicate document names, so any request with two or more untitled documents failed unconditionally with a ValidationException. A per-request document namer now disambiguates with numeric suffixes (document, document-2, and so on) and suffixes titled documents only on an actual collision, on both the Converse and Responses replay paths (thanks [@Huang-404-Q](https://github.com/Huang-404-Q)!)
* Bedrock Text Document Source - Converse rejects document blocks that use a text-only DocumentSource unless citations are explicitly enabled, so plain text formats (text/plain, text/markdown, text/csv, text/html) failed with must set one of the following keys: bytes, s3Location. All document content, including data URLs, percent-encoded payloads and file_data, now ships base64-encoded through source.bytes
* Bedrock Tool Result Images - Some Bedrock-hosted models (OpenAI and Grok families) reject image blocks placed directly inside a toolResult in Converse, even though they accept images in tool output via Responses. A hoistToolResultImages pass moves images out of toolResult blocks and re-inserts them after the last tool result in the same message, leaving a placeholder text block so the now image-free result is not rejected for being empty. A datasheet row supports_converse_tool_result_images overrides the family-level default
* gpt-oss Message Mistagging on Mantle - Claude Code replaying a prior assistant message through POST /anthropic/v1/messages at a Bedrock Mantle model was rejected with hundreds of validation errors: the Bedrock-grouped ingress converter tagged user and system input text as output_text (only input_text is valid on input messages) and omitted the required status on replayed assistant messages. Bedrock requests with no explicit max_tokens now also populate it from the model's known capacity instead of truncating silently

## 🐞 Fixed (cont. 5)

* Azure Foundry Output Token Cap - Azure Foundry deployments of Fireworks-hosted models were silently capped at 4096 output tokens on /openai/v1/responses because Microsoft routes those models through chat completions internally. The Azure provider now checks the model's datasheet supported_endpoints and transparently serves both Responses and ResponsesStream through /openai/v1/chat/completions when /v1/responses is absent. Separately, a turn truncated by the output-token cap on any OpenAI-shaped Responses provider now reports stop_reason: max_tokens on the Anthropic egress instead of hiding the truncation as end_turn
* Gemini Inline Image and Audio Dropped - Gemini image-generation output (inlineData) was silently dropped on /v1/chat/completions, both unary and streaming (thanks [@Atharva-Kanherkar](https://github.com/Atharva-Kanherkar)!)
* Gemini Image Edit Misclassified - isImageEditRequest only checked contents[0].parts[0], so a request with the prompt text before the inlineData part, which is the ordering in Google's own REST edit sample, was misclassified as image generation: the image never reached Vertex and the model invented a picture from the prompt alone, returning HTTP 200. Detection now scans all parts across all contents. imageConfig.aspectRatio is also preserved as a typed parameter instead of being folded into a WxH size string that collapsed any unsupported ratio to 1:1
* Gemini Per-Part Media Resolution Dropped - Part was missing mediaResolution, which overrides generationConfig.mediaResolution for a single part, and because Part.UnmarshalJSON decodes into a closed alias the key was discarded before any conversion ran. Per-part image and PDF tokenization fell back to the model default, so an ULTRA_HIGH image billed about 21k prompt tokens through /genai instead of about 22.1k direct. The field now round-trips both spellings end to end and is stripped on the OpenAI wire path where it is unknown
