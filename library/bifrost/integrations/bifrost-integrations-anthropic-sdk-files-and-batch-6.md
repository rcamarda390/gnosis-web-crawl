---
title: "Files and Batch API: Provider-Specific Notes"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/anthropic-sdk/files-and-batch.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Files and Batch API: Provider-Specific Notes."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-anthropic-sdk-files-and-batch.md
  - by-subject/bifrost/integrations/bifrost-integrations-anthropic-sdk-files-and-batch-5.md
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/anthropic-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Files and Batch API: Provider-Specific Notes.

## Provider-Specific Notes

| Provider | Header Value | File Upload | Batch Type | Models |
| - | - | - | - | - |
| Anthropic | anthropic or omit | ✅ Beta API | Inline requests | claude-3-* |
| OpenAI | openai | ✅ Beta API | Inline requests | gpt-4o-*, gpt-4-* |
| Gemini | gemini | ✅ Beta API | Inline requests | gemini-1.5-* |
| Bedrock | bedrock | ❌ Use Bedrock SDK | File-based (S3) | anthropic.claude-* |

## Next Steps

* [Overview](by-subject/bifrost/integrations/bifrost-integrations-anthropic-sdk-overview.md) - Anthropic SDK integration basics
* [Configuration](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md) - Bifrost setup and configuration
* [Core Features](https://docs.getbifrost.ai/features/) - Governance, semantic caching, and more
