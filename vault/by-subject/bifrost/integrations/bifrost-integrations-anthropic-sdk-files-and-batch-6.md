---
title: "Files and Batch API: Provider-Specific Notes"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/anthropic-sdk/files-and-batch.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Files and Batch API: Provider-Specific Notes."
relates_to: ["bifrost-integrations-anthropic-sdk-files-and-batch", "bifrost-integrations-anthropic-sdk-files-and-batch-5"]
---

# Files and Batch API

> Source: https://docs.getbifrost.ai/integrations/anthropic-sdk/files-and-batch.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Files and Batch API: Provider-Specific Notes.

## Provider-Specific Notes

| Provider | Header Value | File Upload | Batch Type | Models |
| - | - | - | - | - |
| **Anthropic** | `anthropic` or omit | ✅ Beta API | Inline requests | `claude-3-*` |
| **OpenAI** | `openai` | ✅ Beta API | Inline requests | `gpt-4o-*`, `gpt-4-*` |
| **Gemini** | `gemini` | ✅ Beta API | Inline requests | `gemini-1.5-*` |
| **Bedrock** | `bedrock` | ❌ Use Bedrock SDK | File-based (S3) | `anthropic.claude-*` |

***

## Next Steps

* **[Overview](./overview)** - Anthropic SDK integration basics
* **[Configuration](../../quickstart/gateway/provider-configuration)** - Bifrost setup and configuration
* **[Core Features](../../features/)** - Governance, semantic caching, and more

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
