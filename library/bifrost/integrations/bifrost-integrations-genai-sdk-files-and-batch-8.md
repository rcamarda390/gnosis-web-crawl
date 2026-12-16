---
title: "Files and Batch API: Provider-Specific Notes"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/genai-sdk/files-and-batch.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Files and Batch API: Provider-Specific Notes."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-files-and-batch.md
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-files-and-batch-7.md
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/genai-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Files and Batch API: Provider-Specific Notes.

## Provider-Specific Notes

| Provider | Header Value | File Upload | Batch Type | Models |
| - | - | - | - | - |
| Gemini | gemini or omit | Native storage | File or Inline | gemini-1.5-* |
| OpenAI | openai | Native storage | File or Inline | gpt-4o-*, gpt-4-* |
| Anthropic | anthropic | Not supported | Inline only | claude-3-* |
| Bedrock | bedrock | Use Bedrock SDK | Use Bedrock SDK | anthropic.claude-* |

> [!NOTE]
>
> * Gemini and OpenAI support both file-based and inline batch creation
> * Anthropic only supports inline batch requests via this SDK
> * Bedrock requires the [Bedrock SDK](by-subject/bifrost/integrations/bifrost-integrations-bedrock-sdk-files-and-batch.md) for full batch support

## Next Steps

* [Overview](by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-overview.md) - GenAI SDK integration basics
* [Configuration](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md) - Bifrost setup and configuration
* [Core Features](https://docs.getbifrost.ai/features/) - Governance, semantic caching, and more
