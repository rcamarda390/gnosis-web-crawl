---
title: "v2.2.0: 🐙 Closed GitHub Issues (cont. 11)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.2.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.2.0: 🐙 Closed GitHub Issues (cont. 11)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-14.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-2-0-16.md
---

# v2.2.0

> Source: https://docs.getbifrost.ai/changelogs/v2.2.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.2.0: 🐙 Closed GitHub Issues (cont. 11).

## 🐙 Closed GitHub Issues (cont. 11)

* fix: Anthropic server-side tool search survives the Bedrock-native invoke ingress end to end. tool_search_tool_* was dropped during the Converse-shaped intermediate conversion, leaving the egress predicate blind to the tool and routing the request to Converse where server-side tool search is unavailable; the tool is now carried as an ingress-only marker (json:"-", never reaching a Converse body) and the neutral tool is rebuilt in ToBifrostResponsesRequest along with defer_loading. Results are returned as a server_tool_use plus tool_search_tool_result pair rather than a client tool_use, which Anthropic rejects when the caller echoes a tool_result for the srvtoolu_ ID on the next turn, on both the unary and streaming paths; BedrockContentBlock.UnmarshalJSON gained server_tool_use and tool_search_tool_result cases so replayed turns round-trip unchanged instead of falling through to empty structs; and the Anthropic-native response path carries the same blocks
* fix: native Gemini generateContent image requests routed through /genai no longer return HTTP 200 while silently ignoring part of the request. isImageEditRequest only inspected contents[0].parts[0], so a request with the prompt text before the inlineData part, the ordering in Google's own REST edit sample, was misclassified as image generation: the image never reached Vertex and the model invented a picture from the prompt alone. Detection now scans every part across every content. imageConfig.aspectRatio is preserved as a typed aspect_ratio param that both outbound converters prefer, instead of being folded into a WxH size string that collapsed any ratio outside 1:1, 3:4, 4:3, 9:16 and 16:9 back to square

## 🐙 Closed GitHub Issues (cont. 12)

* fix: Gemini Part gained mediaResolution, the per-part override for generationConfig.mediaResolution. Part.UnmarshalJSON decodes into a closed alias, so the key was discarded before any conversion ran and per-part image and PDF tokenization fell back to the model default; an ULTRA_HIGH image billed about 21k prompt tokens through /genai instead of about 22.1k direct. Both the mediaResolution and media_resolution spellings are parsed, the value round-trips through ResponsesMessageContentBlock and is reconstructed on the outbound part, and it is stripped on the OpenAI wire path where the field is unknown
* fix: image blocks inside a Bedrock Converse toolResult are hoisted out and re-inserted immediately after the last tool result in the same message, with a placeholder text block left behind so the now image-free result is not rejected for being empty. Some Bedrock-hosted models, notably the OpenAI and Grok families, reject nested tool-result images on Converse even though they accept images in tool output via the Responses API. BedrockModelSupportsToolResultImages supplies the name-based default and the datasheet field supports_converse_tool_result_images (new ModelCapabilities field and ModelCaps.SupportsConverseToolResultImages) overrides it per row
