---
title: "AWS Bedrock: Image Block Example (image_url)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS Bedrock: Image Block Example (image_url)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-9.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-11.md
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS Bedrock: Image Block Example (image_url).

## Image Block Example (image_url)

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "bedrock/anthropic.claude-3-5-sonnet-20241022-v2:0",
>     "messages": [
>       {
>         "role": "user",
>         "content": [
>           {"type": "text", "text": "What is in this image?"},
>           {
>             "type": "image_url",
>             "image_url": {
>               "url": "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAA..."
>             }
>           }
>         ]
>       }
>     ]
>   }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> // Note: In the Go SDK, ChatContentBlockTypeImage maps to the OpenAI-compatible "image_url" block.
> resp, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
>     Provider: schemas.Bedrock,
>     Model:    "anthropic.claude-3-5-sonnet-20241022-v2:0",
>     Input: []schemas.ChatMessage{
>         {
>             Role: schemas.ChatMessageRoleUser,
>             Content: &schemas.ChatMessageContent{
>                 ContentBlocks: []schemas.ChatContentBlock{
>                     {
>                         Type: schemas.ChatContentBlockTypeText,
>                         Text: schemas.Ptr("What is in this image?"),
>                     },
>                     {
>                         Type: schemas.ChatContentBlockTypeImage,
>                         ImageURLStruct: &schemas.ChatInputImage{
>                             URL: "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAA...",
>                         },
>                     },
>                 },
>             },
>         },
>     },
> })
> ```

## File Block Example (file → Bedrock document)

> [tab] Gateway
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/v1/chat/completions \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "bedrock/anthropic.claude-3-5-sonnet-20241022-v2:0",
>     "messages": [
>       {
>         "role": "user",
>         "content": [
>           {"type": "text", "text": "Summarize this document."},
>           {
>             "type": "file",
>             "file": {
>               "file_data": "JVBERi0xLjQKJcfs...",
>               "filename": "report.pdf",
>               "file_type": "application/pdf"
>             }
>           }
>         ]
>       }
>     ]
>   }'
> ```

> [tab] Go SDK
>
> ```go theme={null}
> resp, err := client.ChatCompletionRequest(schemas.NewBifrostContext(ctx, schemas.NoDeadline), &schemas.BifrostChatRequest{
>     Provider: schemas.Bedrock,
>     Model:    "anthropic.claude-3-5-sonnet-20241022-v2:0",
>     Input: []schemas.ChatMessage{
>         {
>             Role: schemas.ChatMessageRoleUser,
>             Content: &schemas.ChatMessageContent{
>                 ContentBlocks: []schemas.ChatContentBlock{
>                     {
>                         Type: schemas.ChatContentBlockTypeText,
>                         Text: schemas.Ptr("Summarize this document."),
>                     },
>                     {
>                         Type: schemas.ChatContentBlockTypeFile,
>                         File: &schemas.ChatInputFile{
>                             FileData: schemas.Ptr("JVBERi0xLjQKJcfs..."),
>                             Filename: schemas.Ptr("report.pdf"),
>                             FileType: schemas.Ptr("application/pdf"),
>                         },
>                     },
>                 },
>             },
>         },
>     },
> })
> ```

Note: file_data is raw base64-encoded content (no data: URI prefix, unlike image_url).

Formats currently supported by Bifrost's Bedrock document conversion path: pdf, txt, md, html, csv, doc, docx, xls, xlsx.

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

This standalone cachePoint block is a Bifrost/Bedrock extension (not OpenAI-standard) and should be used only with the Bedrock provider.
