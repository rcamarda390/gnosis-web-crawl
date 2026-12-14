---
title: "DeepSeek: Forced Tool Choice"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/deepseek.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use DeepSeek: Forced Tool Choice."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-deepseek.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-deepseek-2.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-deepseek-4.md
---

# DeepSeek

> Source: https://docs.getbifrost.ai/providers/supported-providers/deepseek.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use DeepSeek: Forced Tool Choice.

## Forced Tool Choice

DeepSeek models run with thinking enabled by default, even when no reasoning parameter is set, and reject certain forced tool_choice combinations while thinking is on. Bifrost automatically disables thinking (thinking: {"type": "disabled"}) to avoid this, but which combination triggers the fix depends on the endpoint mode:

* Default (OpenAI-compatible): Thinking is disabled when tool_choice is the generic "required" string (forcing some tool call, without pinning a specific one).
* use_anthropic_endpoints: true: Thinking is disabled when tool_choice pins a specific named function, for both Chat Completions and the Responses API. tool_choice: "required"/"any" is left untouched in this mode, since DeepSeek's Anthropic-compatible endpoint accepts that combination with thinking on.

## Extra Parameters

DeepSeek enables passthrough extra parameters for Chat Completions and Text Completions when using the default OpenAI-compatible endpoints. Extra parameters are not passed through by default when use_anthropic_endpoints is enabled.

## 2. Responses API

* Default (OpenAI-compatible): Responses requests fall back to Chat Completions, the same conversion pattern used by other OpenAI-compatible-only providers:

  ```
  ResponsesRequest → ChatRequest → Response conversion
  ```

* use_anthropic_endpoints: true: Responses requests are sent natively to DeepSeek's Anthropic-compatible endpoint at /anthropic/v1/messages — there is no internal conversion to Chat Completions. Both non-streaming and streaming Responses requests build an Anthropic-format request body directly from the BifrostResponsesRequest and convert the response back to Bifrost's Responses format.

Same parameter support as Chat Completions in either mode, with response format differences (output items instead of message content).

## 3. Text Completions

DeepSeek supports beta text/FIM (Fill-In-Middle) completions through /beta/completions, regardless of use_anthropic_endpoints:

| Parameter | Mapping |
| - | - |
| prompt | Sent as-is |
| suffix | Enables FIM mode — text that should follow the completion; sent as-is |
| max_tokens | max\_tokens |
| temperature | temperature |
| top_p | top\_p |
| stop | stop sequences |
| echo | echo |
| logprobs | logprobs |
| extra_params | Passed through to DeepSeek (e.g. thinking control) |

Setting suffix alongside prompt puts the request in FIM mode: DeepSeek generates the text that belongs between prompt and suffix rather than a plain continuation of prompt.

Response returns choices[].text with completion text.

## 4. Text Completions Streaming

Streaming text completions use DeepSeek's OpenAI-compatible SSE format on /beta/completions.

## 5. List Models

Lists available models from DeepSeek through /models.

## Unsupported Features

| Feature | Reason |
| - | - |
| Embedding | Not offered by DeepSeek API through this provider |
| Image Generation | Not offered by DeepSeek API through this provider |
| Speech/TTS | Not offered by DeepSeek API through this provider |
| Transcription/STT | Not offered by DeepSeek API through this provider |
| Batch Operations | Not offered by DeepSeek API through this provider |
| File Management | Not offered by DeepSeek API through this provider |
| Cached Content | Only Gemini and Vertex AI support cached content in Bifrost |
| Container Management | Not offered by DeepSeek API through this provider |
| Token Counting | Not offered by DeepSeek API through this provider |
| Rerank/OCR/Video | Not offered by DeepSeek API through this provider |
