---
title: "Google Gemini: 13. Realtime (Live)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/gemini.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Google Gemini: 13. Realtime (Live)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-gemini.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-gemini-10.md
---

# Google Gemini

> Source: https://docs.getbifrost.ai/providers/supported-providers/gemini.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Google Gemini: 13. Realtime (Live).

## 13. Realtime (Live)

Gemini Live models such as gemini-3.1-flash-live-preview and gemini-3.8-live take speech in and answer in speech over a WebSocket. Bifrost serves them on two routes:

| Route | Protocol | Use it for |
| - | - | - |
| /v1/realtime?model=gemini/gemini-3.1-flash-live-preview | OpenAI Realtime | Apps written for the OpenAI Realtime API. Bifrost translates the events to Live and back |
| /genai/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent | Google Live | Clients that already speak Live, such as the Google GenAI SDK. Frames are relayed as they are |

Authenticate with your Bifrost virtual key, as on any other route.

OpenAI Realtime route

```bash theme={null}
wscat -c "ws://localhost:8080/v1/realtime?model=gemini/gemini-3.1-flash-live-preview" \
  -H "Authorization: Bearer $BIFROST_KEY"
```

Configure the session once, then ask a question:

```json theme={null}
{"type":"session.update","session":{"type":"realtime","output_modalities":["audio"],"instructions":"Answer in one short sentence."}}
{"type":"conversation.item.create","item":{"type":"message","role":"user","content":[{"type":"input_text","text":"Say hello."}]}}
{"type":"response.create"}
```

The answer streams back as response.output_audio.delta events (24 kHz PCM), the spoken text arrives in response.output_audio_transcript.done, and response.done carries the usage. To talk instead of type, stream base64 16-bit PCM at 24 kHz with input_audio_buffer.append, or set the rate you send in audio.input.format.rate; Live detects when you stop speaking.

After the first message, a session.update can still change output_modalities (or modalities) and audio.input.format on any Live model, and instructions, tools and tool_choice on Gemini 3 and later. The other settings are fixed when the session opens, so changes to them are ignored.

Google Live route

Point the Google GenAI SDK at Bifrost and use your virtual key as the API key:

## 13. Realtime (Live) (cont. 1)

```python theme={null}
from google import genai
from google.genai import types

client = genai.Client(
    api_key="BIFROST_KEY",
    http_options=types.HttpOptions(base_url="https://your-gateway/genai"),
)
```

Then use client.aio.live.connect(...) as you would with Google's own API.

## Caveats

> [accordion] Tool Response Grouping
>
> Severity: High
> Behavior: Consecutive tool response messages merged into single user message
> Impact: Message count and structure changes
> Code: chat.go:627-678

> [accordion] Thinking Content Handling
>
> Severity: Medium
> Behavior: Thought content appears as text parts with thought: true flag
> Impact: Requires checking thought flag to distinguish from regular text
> Code: chat.go:242-244, 302-304

> [accordion] Function Call Arguments Serialization
>
> Severity: Low
> Behavior: Tool call args (object) converted to arguments (JSON string)
> Impact: Requires JSON parsing to access arguments
> Code: chat.go:101-106

> [accordion] Thought Signature Base64 Encoding
>
> Severity: Low
> Behavior: thoughtSignature base64 URL-safe encoded, auto-converted during unmarshal
> Impact: Transparent to user; handled automatically
> Code: types.go:1048-1063

> [accordion] Streaming Finish Reason Timing
>
> Severity: Medium
> Behavior: finish_reason only present in final stream chunk with usage metadata
> Impact: Cannot determine completion until end of stream
> Code: chat.go:206-208, 325-328

> [accordion] Cached Content Token Reporting
>
> Severity: Low
> Behavior: Cached tokens reported in prompt_tokens_details.cached_tokens, cannot distinguish cache creation vs read
> Impact: Billing estimates may be approximate
> Code: utils.go:270-274

> [accordion] System Instruction Integration
>
> Severity: Medium
> Behavior: System instructions become systemInstruction field (separate from messages), not included in message array
> Impact: Structure differs from OpenAI's system message approach
> Code: responses.go:34-46
