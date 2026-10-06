---
title: "AWS Bedrock: File Block Example (`file` → Bedrock `document`)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use AWS Bedrock: File Block Example (`file` → Bedrock `document`)."
relates_to: ["bifrost-providers-supported-providers-bedrock", "bifrost-providers-supported-providers-bedrock-9", "bifrost-providers-supported-providers-bedrock-11"]
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use AWS Bedrock: File Block Example (`file` → Bedrock `document`).

## File Block Example (`file` → Bedrock `document`)

<Tabs>
  <Tab title="Gateway">
    ```bash theme={null}
    curl -X POST http://localhost:8080/v1/chat/completions \
      -H "Content-Type: application/json" \
      -d '{
        "model": "bedrock/anthropic.claude-3-5-sonnet-20241022-v2:0",
        "messages": [
          {
            "role": "user",
            "content": [
              {"type": "text", "text": "Summarize this document."},
              {
                "type": "file",
                "file": {
                  "file_data": "JVBERi0xLjQKJcfs...",
                  "filename": "report.pdf",
                  "file_type": "application/pdf"
                }
              }
            ]
          }
        ]
      }'
    ```
  </Tab>

  <Tab title="Go SDK">
    ```go theme={null}
    resp, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
        Provider: schemas.Bedrock,
        Model:    "anthropic.claude-3-5-sonnet-20241022-v2:0",
        Input: []schemas.ChatMessage{
            {
                Role: schemas.ChatMessageRoleUser,
                Content: &schemas.ChatMessageContent{
                    ContentBlocks: []schemas.ChatContentBlock{
                        {
                            Type: schemas.ChatContentBlockTypeText,
                            Text: schemas.Ptr("Summarize this document."),
                        },
                        {
                            Type: schemas.ChatContentBlockTypeFile,
                            File: &schemas.ChatInputFile{
                                FileData: schemas.Ptr("JVBERi0xLjQKJcfs..."),
                                Filename: schemas.Ptr("report.pdf"),
                                FileType: schemas.Ptr("application/pdf"),
                            },
                        },
                    },
                },
            },
        },
    })
    ```
  </Tab>
</Tabs>

## File Block Example (`file` → Bedrock `document`) (cont. 1)

Note: `file_data` is raw base64-encoded content (no `data:` URI prefix, unlike `image_url`).

Formats currently supported by Bifrost's Bedrock document conversion path: `pdf`, `txt`, `md`, `html`, `csv`, `doc`, `docx`, `xls`, `xlsx`.

## Standalone Cache Point Example (Bedrock-specific)

```json theme={null}
{
  "role": "system",
  "content": [
    { "type": "text", "text": "Long context to cache" },
    { "cachePoint": { "type": "default" } }
  ]
}
```

This standalone `cachePoint` block is a Bifrost/Bedrock extension (not OpenAI-standard) and should be used only with the Bedrock provider.

## Unsupported Block Notes

* `input_audio` blocks are not supported by Bedrock Converse and return an error.
* For chat content conversion, use `file.file_data` for document payloads. `file_url` and `file_id` are not the documented Bedrock chat-content path here.

## Cache Control Locations

Cache directives supported on:

* System content blocks (entire system message)
* User message content blocks (specific parts)
* Tool definitions within tool configuration

## Tool Conversion

Tool definitions are restructured:

* `function.name` → `name` (preserved)
* `function.parameters` → `inputSchema` (Schema format)
* `function.strict` → Dropped (not supported by Bedrock)

### Tool Choice Mapping

| OpenAI | Bedrock |
| - | - |
| `"auto"` | `auto` (default) |
| `"none"` | Omitted (not explicitly supported) |
| `"required"` | `any` |
| Specific tool | `{type: "tool", name: "X"}` |

### Tool Call Handling

Tool calls are converted between formats:

* **Bifrost → Bedrock**: Tool call arguments converted from JSON object to `input` field
* **Bedrock → Bifrost**: Tool use results with `toolUseId`, converted back to Bifrost format
* **Tool results**: Merged consecutive tool messages into single user message
