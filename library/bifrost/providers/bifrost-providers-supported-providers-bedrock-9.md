---
title: "AWS Bedrock: Reasoning / Thinking"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS Bedrock: Reasoning / Thinking."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-8.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-10.md
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS Bedrock: Reasoning / Thinking.

## Reasoning / Thinking

Documentation: See [Bifrost Reasoning Reference](by-subject/bifrost/providers/bifrost-providers-reasoning.md)

Reasoning/thinking support varies by model family:

### Anthropic Claude Models

Parameter Mapping:

* reasoning.effort → thinkingConfig.type = "enabled" (always enabled when reasoning present)
* reasoning.max_tokens → thinkingConfig.budgetTokens (token budget for thinking)

Critical Constraints:

* Minimum budget: 1024 tokens required; requests below this fail with error
* Dynamic budget: -1 is converted to 1024 automatically

```json theme={null}
// Request
{"reasoning": {"effort": "high", "max_tokens": 2048}}

// Bedrock conversion
{"thinkingConfig": {"type": "enabled", "budgetTokens": 2048}}
```

### Anthropic Nova Models

Parameter Mapping:

* reasoning.effort → reasoningConfig.thinkingLevel ("low" → low, "high" → high)
* reasoning.max_tokens → Max reasoning tokens (affects inference configuration)

```json theme={null}
// Request
{"reasoning": {"effort": "high", "max_tokens": 10000}}

// Bedrock conversion
{"reasoningConfig": {"type": "enabled", "thinkingLevel": "high"}}
```

## Critical Caveats

* System message extraction: System messages are removed from messages array and placed in separate system field
* Tool message grouping: Consecutive tool messages are merged into single user message with tool result content blocks
* Image format: Only base64/data URI supported; remote image URLs are not supported by Bedrock Converse API
* Document support: Bifrost's Bedrock conversion path currently supports PDF, CSV, DOC, DOCX, XLS, XLSX, HTML, TXT, MD formats

## Supported Chat Content Blocks

The Chat Completions request format is OpenAI-compatible for standard blocks (type: "text", type: "image_url", type: "file"). Bifrost converts these blocks to Bedrock Converse blocks internally. Bedrock-specific extensions (for example, standalone cachePoint) are also accepted when using the Bedrock provider.

| Block Type | Request Shape (Bifrost/OpenAI) | Bedrock Handling | Support |
| - | - | - | - |
| Text | {"type":"text","text":"..."} | Converted to Bedrock text block | ✅ |
| Image | {"type":"image_url","image_url":{"url":"data:image/png;base64,..."}} | Converted to Bedrock image.source.bytes | ✅ (base64/data URI only) |
| File | {"type":"file","file":{...}} | Converted to Bedrock document block | ✅ |
| Input audio | {"type":"input_audio",...} | Returns audio input not supported in Bedrock Converse API | ❌ |
| Standalone cache point | {"cachePoint":{"type":"default"}} (no outer type field) | Converted to Bedrock cachePoint marker | ✅ (Bedrock-specific extension) |

## Image Conversion

* Request shape (client → Bifrost): type: "image_url" with image_url.url set to a data URI/base64 image
* Internal Bedrock shape (Bifrost → Bedrock): Converted to image: { format, source: { bytes } }
* URL images: ❌ Not supported - Will fail if attempted
* Documents: Converted to document content blocks with MIME types
