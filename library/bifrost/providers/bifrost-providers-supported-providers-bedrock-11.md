---
title: "AWS Bedrock: Unsupported Block Notes"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS Bedrock: Unsupported Block Notes."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-10.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-12.md
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS Bedrock: Unsupported Block Notes.

## Unsupported Block Notes

* input_audio blocks are not supported by Bedrock Converse and return an error.
* For chat content conversion, use file.file_data for document payloads. file_url and file_id are not the documented Bedrock chat-content path here.

## Cache Control Locations

Cache directives supported on:

* System content blocks (entire system message)
* User message content blocks (specific parts)
* Tool definitions within tool configuration

## Tool Conversion

Tool definitions are restructured:

* function.name → name (preserved)
* function.parameters → inputSchema (Schema format)
* function.strict: true → toolSpec.strict for Claude models ([strict tool use](https://docs.aws.amazon.com/bedrock/latest/userguide/structured-output.html)); strict: false is the default and is omitted, and strict is dropped for other model families. Some inference profiles do not support structured outputs (for example Claude Haiku 4.5 through in.anthropic), and Bedrock returns a 400 for strict: true there

### Tool Choice Mapping

| OpenAI | Bedrock |
| - | - |
| "auto" | auto (default) |
| "none" | Omitted (not explicitly supported) |
| "required" | any |
| Specific tool | {type: "tool", name: "X"} |

### Tool Call Handling

Tool calls are converted between formats:

* Bifrost → Bedrock: Tool call arguments converted from JSON object to input field
* Bedrock → Bifrost: Tool use results with toolUseId, converted back to Bifrost format
* Tool results: Merged consecutive tool messages into single user message

## Structured Output

A json_schema response_format (Chat Completions), text.format (Responses API) or output_config.format (/anthropic/v1/messages) is sent to Converse as native structured output whenever the model supports it:

```json theme={null}
// Request
{
  "response_format": {
    "type": "json_schema",
    "json_schema": {
      "name": "person",
      "schema": {
        "type": "object",
        "properties": {
          "name": {"type": "string"},
          "age": {"type": "number"}
        },
        "required": ["name", "age"]
      }
    }
  }
}

// Bedrock Converse request (internal)
{
  "outputConfig": {
    "textFormat": {
      "type": "json_schema",
      "structure": {
        "jsonSchema": {
          "name": "person",
          "schema": "{\"type\":\"object\",\"properties\":{...},\"required\":[\"name\",\"age\"],\"additionalProperties\":false}"
        }
      }
    }
  }
}
```

Bedrock constrains decoding to the schema, the reply is a plain text block holding the JSON, and your own tools and tool_choice are left untouched.

Which models use native structured output. The model's supports_native_structured_output entry in the Bifrost model catalog decides. Without an entry, Claude Haiku, Sonnet and Opus 4.5 and later and OpenAI GPT models (not gpt-oss) use it. Every other model keeps the synthetic tool described below. For models other than Claude, the schema must also have "type": "object" at the top level; any other schema, such as a top-level array, uses the synthetic tool, so your tools and tool_choice are handled as described under Synthetic tool fallback.

GPT models. Bifrost also sends additionalModelRequestFields.text.format.strict: true. Without it, GPT on Bedrock treats the schema as a hint rather than a constraint.
