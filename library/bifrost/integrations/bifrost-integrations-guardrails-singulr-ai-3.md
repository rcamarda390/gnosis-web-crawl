---
title: "Singulr AI: Supported Content and Limitations"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/singulr-ai.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Singulr AI: Supported Content and Limitations."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-singulr-ai.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-singulr-ai-2.md
---

# Singulr AI

> Source: https://docs.getbifrost.ai/integrations/guardrails/singulr-ai.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Singulr AI: Supported Content and Limitations.

## Supported Content and Limitations

* LLM input and output: Singulr evaluates text-bearing request and response content. Input redaction targets the current message; output redaction targets the final assistant response.
* Conversation context: Bifrost can include prior conversation when evaluating input or output. Prior turns provide context but are not redaction targets.
* Tool calls and tool results: Singulr can block content in tool-call arguments and tool-result content, but Bifrost does not redact those fields with Singulr spans.
* Images and files: This integration sends text content, not image pixels, file bytes, or arbitrary binary payloads.

For shared rule behavior, CEL scoping, streaming replay, and audit logging, see [Guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md). For the general redaction model, see [Guardrail Redaction](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-redaction.md).
