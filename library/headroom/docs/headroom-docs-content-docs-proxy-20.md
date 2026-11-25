---
title: "Proxy Server: POST /v1/compress (cont. 15)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Proxy Server: POST /v1/compress (cont. 15)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-19.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-21.md
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Proxy Server: POST /v1/compress (cont. 15).

## POST /v1/compress (cont. 15)

Gemini and Bedrock Converse bodies. Besides messages (OpenAI chat or Anthropic) and input (OpenAI Responses), the request half accepts a native Gemini generateContent body (contents, with systemInstruction or system_instruction, and no messages) and a Bedrock Converse body (messages whose content blocks carry no type: text, toolUse, toolResult, cachePoint, …, with system as a list of blocks). Send model as usual. Text parts, functionResponse.response strings and Converse toolResult text and json blocks are compressed, and body comes back in the same shape with every other part byte-identical (thoughtSignature, functionCall, inlineData, toolUse, cachePoint, reasoningContent); a JSON slot is only rewritten when the result still parses. Their tools/toolConfig pass through untouched, output steering is skipped, and no re-drive is armed, so obligations never contains redrive for these shapes. Top-level messages in the answer is the chat-shaped view for Gemini and the Converse list for Converse. Only a gateway turn gets this treatment: without a gateway block the endpoint behaves as before. config.frozen_message_count and config.protect_recent count native messages (Gemini contents entries, Converse messages), and session.frozen_message_count comes back in the same units; the /v1/usage reply's frozen_message_count counts Headroom's internal view messages instead. Relayed usage may be Gemini's usageMetadata (promptTokenCount, candidatesTokenCount, cachedContentTokenCount) or Converse's usage (inputTokens, outputTokens, cacheReadInputTokens, cacheWriteInputTokens), or the whole provider response carrying either. Request hooks run stream-safe-only for these shapes. config.mode: "ccr" is rejected with a 400 (invalid_request) for these shapes, whatever the gateway's capabilities: Headroom cannot add headroom_retrieve to their tools, so a marker could never be resolved. Every other mode is marker-free for them, and cross-turn dedup pointers are off because they would count Headroom's view messages.

## POST /v1/compress (cont. 16)

Turn hooks registered by proxy extensions run here as they do on the proxy path. Request hooks run stream-safe-only unless can_redrive and session_affinity are both true — a hook that must see the response is skipped when the gateway cannot come back with one. Hook savings show up as turn_hook and turn_hook:tools:<n>tok. In session mode hooks run after the replay overlay and before the snapshot, so a hook that is not a pure function of its input busts the prefix exactly as it would on the proxy.

The response keeps every field above and adds six:

```json
{
  "messages": [{ "role": "user", "content": "..." }],
  "tokens_before": 15000,
  "tokens_after": 3500,
  "body": {
    "model": "gpt-4o",
    "messages": [{ "role": "user", "content": "..." }],
    "tools": [{ "type": "function", "function": { "name": "search", "parameters": {} } }],
    "temperature": 0.2
  },
  "turn_id": "3d2f6c0e0b0a4e1a9c1b2f3d4e5f6a7b",
  "route": { "model": "gpt-4o", "provider": "openai", "service_tier": null, "reason": "" },
  "obligations": ["relay_usage"],
  "gateway": { "can_redrive": false, "can_relay_response": true, "session_affinity": true },
  "headers": {}
}
```
