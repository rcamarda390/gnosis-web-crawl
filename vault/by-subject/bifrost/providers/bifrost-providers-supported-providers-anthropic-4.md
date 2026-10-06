---
title: "Anthropic: Reasoning / Thinking"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/anthropic.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Anthropic: Reasoning / Thinking."
relates_to: ["bifrost-providers-supported-providers-anthropic", "bifrost-providers-supported-providers-anthropic-3", "bifrost-providers-supported-providers-anthropic-5"]
---

# Anthropic

> Source: https://docs.getbifrost.ai/providers/supported-providers/anthropic.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Anthropic: Reasoning / Thinking.

## Reasoning / Thinking

**Documentation**: See [Bifrost Reasoning Reference](/providers/reasoning)

### Parameter Mapping

* `reasoning.effort` → `thinking.type` (always mapped to `"enabled"`)
* `reasoning.max_tokens` → `thinking.budget_tokens` (token budget for thinking)

### Critical Constraints

* **Minimum budget**: 1024 tokens required; requests below this **fail with error**
* **Dynamic budget**: `-1` is converted to `1024` automatically

### Example

```json theme={null}
// Request
{"reasoning": {"effort": "high", "max_tokens": 2048}}

// Anthropic conversion
{"thinking": {"type": "enabled", "budget_tokens": 2048}}
```

## Message Conversion

### Critical Caveats

* **System message extraction**: System messages are **removed from messages array** and placed in separate `system` field. Multiple system messages become separate text blocks in the system array.
* **Tool message grouping**: Consecutive tool messages are **merged into single user message** with `tool_result` content blocks.

### Image Conversion

* **URL images**: `{"type": "image_url", "image_url": {}}` → `{"type": "image", "source": {"type": "url", ...}}`
* **Base64 images**: Data URL → `{"type": "image", "source": {"type": "base64", "media_type": "image/png", ...}}`

### Cache Control Locations

Cache directives supported on: system content blocks, user message content blocks, tool definitions (see [Cache Control](#cache-control) examples above)

## Tool Conversion

Tool definitions are restructured: `function.name` → `name`, `function.parameters` → `input_schema`, `function.strict` is dropped.

Tool choice mapping: `"auto"` → `auto` | `"none"` → `none` | `"required"` → `any` | Specific tool → `{"type": "tool", "name": "X"}`

## Response Conversion

### Field Mapping

* `stop_reason` → `finish_reason`: `end_turn`/`stop_sequence` → `stop`, `max_tokens` → `length`, `tool_use` → `tool_calls`
* `input_tokens + cache_read_input_tokens + cache_creation_input_tokens` → `prompt_tokens` (all cache counts rolled into the total)
* Cache token breakdown surfaced in `prompt_tokens_details`:
  * `cache_read_input_tokens` → `prompt_tokens_details.cached_read_tokens`
  * `cache_creation_input_tokens` → `prompt_tokens_details.cached_write_tokens`
* `output_tokens` → `completion_tokens`
* `thinking` blocks → `reasoning_details` with index, type, text, and signature fields
* Tool call arguments converted from JSON object → JSON string

## Streaming

Event sequence: `message_start` → `content_block_start` → `content_block_delta` → `content_block_stop` → `message_delta` → `message_stop`

Delta types: `text_delta` → content | `input_json_delta` → tool arguments | `thinking_delta` → reasoning text | `signature_delta` → reasoning signature

***

## Caveats

<Accordion title="System Message Extraction">
  **Severity**: High
  **Behavior**: System messages removed from array, placed in separate `system` field
  **Impact**: Message array structure differs from input
  **Code**: `chat.go:145-167`
</Accordion>

<Accordion title="Tool Message Grouping">
  **Severity**: High
  **Behavior**: Consecutive tool messages merged into single user message
  **Impact**: Message count and structure changes
  **Code**: `chat.go:169-216`
</Accordion>

<Accordion title="Minimum Reasoning Budget">
  **Severity**: High
  **Behavior**: `reasoning.max_tokens` must be >= 1024
  **Impact**: Requests with lower values **fail with error**
  **Code**: `chat.go:113-115`
</Accordion>

<Accordion title="Dynamic Budget Conversion">
  **Severity**: Medium
  **Behavior**: `reasoning.max_tokens = -1` converted to `1024`
  **Impact**: Dynamic budgeting not supported
  **Code**: `chat.go:107-111`
</Accordion>

<Accordion title="Strict Tool Mode Dropped">
  **Severity**: Medium
  **Behavior**: `strict: true` in tool definitions silently dropped
  **Impact**: No schema validation enforcement
  **Code**: `chat.go:43-72`
</Accordion>

<Accordion title="Arguments Serialization">
  **Severity**: Low
  **Behavior**: Tool call `input` (object) serialized to `arguments` (JSON string)
  **Code**: `chat.go:341-350`
</Accordion>

***
