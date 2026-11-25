---
title: "Proxy Server: POST /v1/compress (cont. 12)"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use Proxy Server: POST /v1/compress (cont. 12)."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-18.md
  - by-subject/headroom/docs/headroom-docs-content-docs-proxy-20.md
---

# Proxy Server

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/proxy.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use Proxy Server: POST /v1/compress (cont. 12).

## POST /v1/compress (cont. 12)

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| can_redrive | boolean | false | The gateway can call the provider again with a request Headroom hands it and post the result back. Unlocks re-driving turn hooks and, with config.mode: "ccr", in-band CCR retrieval. Send false for streaming requests. |
| can_relay_response | boolean | false | The gateway will post the provider's status and usage to /v1/compress/response after every turn. |
| session_affinity | boolean | true | The gateway pins this session to one Headroom replica. Pending turns are in-process state, so false disables re-driving for the turn even when can_redrive is set. HEADROOM_COMPRESS_SESSION_STORE shares replay state, not pending turns, so it does not lift this. |
| plugin_version | string | unset | Diagnostics only. |
| request_headers | object | {} | The client's request headers the gateway is willing to hand over, as lowercase name → string value. Only anthropic-beta is read today: when a turn hook asks for an anthropic-beta token, the client's tokens go first in the returned headers; every other name is ignored, so a gateway may pass its whole header map. A non-object block or a non-string value is a 400. Never forwarded anywhere by Headroom. |

What changes on the request half. Every top-level field other than messages, model, token_budget, config and gateway passes through into the returned body: system, tools, temperature, stream, metadata, anything the provider accepts. tools is compacted deterministically (tool_schema_compaction in transforms_applied, plus tool_desc_compaction when HEADROOM_TOOL_DESC_MAX_CHARS is set), so identical tools come back byte-identical every turn. Two more request-only, streaming-safe levers run here exactly as they do on the proxy path:

## POST /v1/compress (cont. 13)

- Tool-search deferral (Anthropic) is an extension's job on this path. OSS core does not mark tools defer_loading on /v1/compress; the [headroom-tool-search](https://github.com/headroomlabs-ai/headroom-tool-search) extension's native tier does, through the turn-hook contract, when it is installed, enabled (HEADROOM_PROXY_EXTENSIONS=tool_search) and licensed. It applies the same primitives as the proxy path (12 or more Anthropic-shaped tools on a first-party Claude model, the same resident set, the same client-already-searching check, HEADROOM_TOOL_SEARCH=0 as the kill switch), is a pure function of the input tools so the tools prefix keeps prompt-caching turn over turn, and is named tool_search:native_deferral:<n>tools:<n>tok in transforms_applied and credited as tool_schema_tokens_saved in /stats. Without the extension the tools pass through compacted and headers is {}. Tool-search history repair stays in core regardless: once a transcript carries Anthropic's tool-search blocks, a later request whose tools cannot support them (a side request with a smaller tools array) has those blocks replaced in place by an inert placeholder text block, as on the proxy path (router:tool_search_repair:<n>blocks).
- Output steering. When the output shaper is on (HEADROOM_OUTPUT_SHAPER=1 or the proxy_output_shaper rollout; off in mode="cache" for steering), the byte-stable verbosity block is appended to the tail of system (Anthropic) or the last system/developer message (OpenAI chat), the conversation-stable HEADROOM_OUTPUT_HOLDOUT arm is honoured, and the output_shaper:stratum:… / output_shaper:control:… label rides transforms_applied — it is what turns the response half's relayed output_tokens into output savings in /stats. The block is identical every turn, so the prefix still caches; it is applied to the returned body only, never to the session snapshot, so it is re-appended once per turn rather than accumulating.

## POST /v1/compress (cont. 14)

Both fail open: any error leaves the body as built and headers empty.
