---
title: "AWS Bedrock: Structured Output (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS Bedrock: Structured Output (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-11.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-13.md
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS Bedrock: Structured Output (cont. 1).

## Structured Output (cont. 1)

Claude schema rules. Claude requires every object in the schema to set additionalProperties: false, so Bifrost adds it to any object that leaves it unset. A schema that Claude's structured output cannot accept falls back to the synthetic tool instead of failing. That includes:

* minimum, maximum, multipleOf, maxItems, uniqueItems, minItems above 1
* oneOf, not, patternProperties
* an object with additionalProperties set to true or a schema, or with no properties
* allOf next to the same object's own properties, an allOf with several branches where one contains a $ref, and if, then or else on an object
* a $ref that does not name a $defs or definitions entry directly (for example #/properties/node), and recursive $refs
* unsupported string formats
* more than 10 optional or 16 union-typed properties, counted across the response schema and any tools you mark strict

> [!NOTE]
>
> The first request with a new schema can take up to about 90 seconds while Bedrock compiles it. Later requests with the same schema reuse the compiled grammar for 24 hours.

## Synthetic tool fallback

Models without native structured output receive the schema as a bf_so_* tool, forced with toolChoice where the model allows it:

```json theme={null}
// Bedrock conversion (internal)
{
  "toolConfig": {
    "tools": [{"toolSpec": {"name": "bf_so_person", "inputSchema": {"json": {...}}}}],
    "toolChoice": {"tool": {"name": "bf_so_person"}}
  }
}
```

The tool call's input is returned as the message content, and the tool_calls finish reason is reported as stop.

## Response Conversion

### Field Mapping

* stopReason → finish_reason: endTurn/stopSequence → stop, maxTokens → length, toolUse → tool_calls
* usage.inputTokens + usage.cacheReadInputTokens + usage.cacheWriteInputTokens → prompt_tokens (all cache counts rolled into the total)
* Cache token breakdown surfaced in prompt_tokens_details:
  * usage.cacheReadInputTokens → prompt_tokens_details.cached_read_tokens
  * usage.cacheWriteInputTokens → prompt_tokens_details.cached_write_tokens
* usage.outputTokens → completion_tokens
* reasoning/thinking blocks → reasoning_details with index, type, text, and signature
* Tool call input (object) → arguments (JSON string)

### Structured Output Response

Native structured output comes back as an ordinary text block. On the synthetic tool fallback:

* Tool call with name bf_so_* is treated as structured output
* input object is extracted and returned as contentStr
* Removed from toolCalls array

## Streaming

### Chat Completions Streaming

Event sequence from Bedrock Converse Stream API:

1. Initial message role: contentBlockIndex and role information
2. Content block starts: toolUse blocks with toolUseId, name
3. Content block deltas:
   * Text delta: Incremental text content
   * Tool use delta: Accumulated tool call arguments (JSON)
   * Reasoning delta: Reasoning text and optional signature
4. Message completion: stopReason and final token counts
5. Usage metrics: Token counts, cached tokens, performance metrics

Streaming event conversion:

* Each Bedrock streaming event → Multiple Bifrost chunks as needed
* Tool arguments accumulated across deltas and emitted on block end
* Reasoning content emitted with signature if present

### Text Completion Streaming

❌ Not supported - AWS Bedrock's text completion API does not support streaming.

### Responses API Streaming

Streaming responses use OpenAI-compatible lifecycle events:

* response.created
* response.in_progress
* content_part.start
* content_part.delta
* content_part.done
* function_call_arguments.delta
* function_call_arguments.done
* output_item.done

Special handling:

* Tool arguments accumulated across deltas
* Content block indices mapped to output indices
* Synthetic events emitted for text/reasoning content

## 2. Responses API

The Responses API uses the same underlying converse endpoint but converts between OpenAI's Responses format and Bedrock's Messages format.
