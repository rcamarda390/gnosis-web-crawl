---
title: "API Reference: TypeScript Message Types"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use API Reference: TypeScript Message Types."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-api-reference.md
  - by-subject/headroom/docs/headroom-docs-content-docs-api-reference-6.md
---

# API Reference

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/api-reference.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use API Reference: TypeScript Message Types.

## TypeScript Message Types

<TypeTable type={{
  role: { type: '"system" | "user" | "assistant" | "tool"', description: 'The role of the message sender' },
  content: { type: 'string | ContentPart[] | null', description: 'Message content (string, content parts array, or null for tool-calling assistant messages)' },
  tool_calls: { type: 'ToolCall[]', description: 'Tool calls made by the assistant (assistant messages only)' },
  tool_call_id: { type: 'string', description: 'ID of the tool call this message responds to (tool messages only)' },
}} />

The TypeScript SDK uses the standard OpenAI message format with SystemMessage, UserMessage, AssistantMessage, and ToolMessage variants.
