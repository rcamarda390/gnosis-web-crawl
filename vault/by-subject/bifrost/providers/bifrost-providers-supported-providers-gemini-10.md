---
title: "Google Gemini: Caveats"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/gemini.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Google Gemini: Caveats."
relates_to: ["bifrost-providers-supported-providers-gemini", "bifrost-providers-supported-providers-gemini-9"]
---

# Google Gemini

> Source: https://docs.getbifrost.ai/providers/supported-providers/gemini.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Google Gemini: Caveats.

## Caveats

<Accordion title="Tool Response Grouping">
  **Severity**: High
  **Behavior**: Consecutive tool response messages merged into single user message
  **Impact**: Message count and structure changes
  **Code**: `chat.go:627-678`
</Accordion>

<Accordion title="Thinking Content Handling">
  **Severity**: Medium
  **Behavior**: Thought content appears as `text` parts with `thought: true` flag
  **Impact**: Requires checking `thought` flag to distinguish from regular text
  **Code**: `chat.go:242-244, 302-304`
</Accordion>

<Accordion title="Function Call Arguments Serialization">
  **Severity**: Low
  **Behavior**: Tool call `args` (object) converted to `arguments` (JSON string)
  **Impact**: Requires JSON parsing to access arguments
  **Code**: `chat.go:101-106`
</Accordion>

<Accordion title="Thought Signature Base64 Encoding">
  **Severity**: Low
  **Behavior**: `thoughtSignature` base64 URL-safe encoded, auto-converted during unmarshal
  **Impact**: Transparent to user; handled automatically
  **Code**: `types.go:1048-1063`
</Accordion>

<Accordion title="Streaming Finish Reason Timing">
  **Severity**: Medium
  **Behavior**: `finish_reason` only present in final stream chunk with usage metadata
  **Impact**: Cannot determine completion until end of stream
  **Code**: `chat.go:206-208, 325-328`
</Accordion>

<Accordion title="Cached Content Token Reporting">
  **Severity**: Low
  **Behavior**: Cached tokens reported in `prompt_tokens_details.cached_tokens`, cannot distinguish cache creation vs read
  **Impact**: Billing estimates may be approximate
  **Code**: `utils.go:270-274`
</Accordion>

<Accordion title="System Instruction Integration">
  **Severity**: Medium
  **Behavior**: System instructions become `systemInstruction` field (separate from messages), not included in message array
  **Impact**: Structure differs from OpenAI's system message approach
  **Code**: `responses.go:34-46`
</Accordion>

## Caveats (cont. 1)

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
