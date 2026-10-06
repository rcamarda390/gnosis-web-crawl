---
title: "AWS Bedrock: Supported Chat Content Blocks"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use AWS Bedrock: Supported Chat Content Blocks."
relates_to: ["bifrost-providers-supported-providers-bedrock", "bifrost-providers-supported-providers-bedrock-8", "bifrost-providers-supported-providers-bedrock-10"]
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use AWS Bedrock: Supported Chat Content Blocks.

## Supported Chat Content Blocks

The Chat Completions request format is OpenAI-compatible for standard blocks (`type: "text"`, `type: "image_url"`, `type: "file"`). Bifrost converts these blocks to Bedrock Converse blocks internally. Bedrock-specific extensions (for example, standalone `cachePoint`) are also accepted when using the Bedrock provider.

| Block Type | Request Shape (Bifrost/OpenAI) | Bedrock Handling | Support |
| - | - | - | - |
| Text | `{"type":"text","text":"..."}` | Converted to Bedrock `text` block | ✅ |
| Image | `{"type":"image_url","image_url":{"url":"data:image/png;base64,..."}}` | Converted to Bedrock `image.source.bytes` | ✅ (base64/data URI only) |
| File | `{"type":"file","file":{...}}` | Converted to Bedrock `document` block | ✅ |
| Input audio | `{"type":"input_audio",...}` | Returns `audio input not supported in Bedrock Converse API` | ❌ |
| Standalone cache point | `{"cachePoint":{"type":"default"}}` (no outer `type` field) | Converted to Bedrock `cachePoint` marker | ✅ (Bedrock-specific extension) |

## Image Conversion

* **Request shape (client → Bifrost)**: `type: "image_url"` with `image_url.url` set to a data URI/base64 image
* **Internal Bedrock shape (Bifrost → Bedrock)**: Converted to `image: { format, source: { bytes } }`
* **URL images**: ❌ **Not supported** - Will fail if attempted
* **Documents**: Converted to document content blocks with MIME types

## Image Block Example (`image_url`)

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
              {"type": "text", "text": "What is in this image?"},
              {
                "type": "image_url",
                "image_url": {
                  "url": "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAA..."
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
    // Note: In the Go SDK, ChatContentBlockTypeImage maps to the OpenAI-compatible "image_url" block.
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
                            Text: schemas.Ptr("What is in this image?"),
                        },
                        {
                            Type: schemas.ChatContentBlockTypeImage,
                            ImageURLStruct: &schemas.ChatInputImage{
                                URL: "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAA...",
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
