---
title: "A10 Guardrails: Supported Content and Limitations"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/a10.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use A10 Guardrails: Supported Content and Limitations."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-a10.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-a10-2.md
---

# A10 Guardrails

> Source: https://docs.getbifrost.ai/integrations/guardrails/a10.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use A10 Guardrails: Supported Content and Limitations.

## Supported Content and Limitations

* LLM input and output: A10 evaluates text-bearing request and response content. Each text segment is evaluated and rewritten in place.
* Tool calls: LLM tool-call arguments are sent to A10 as text segments and can be blocked or rewritten.
* Single rewrite owner: A10 rewrites cannot be combined with Bifrost-managed redaction or another provider's transformed output in the same request or response phase. Bifrost fails closed in that case.
* Errors: Non-2xx responses, timeouts, and unparseable A10 responses are treated as provider errors.
* Images and files: This integration sends text content, not image pixels, file bytes, or arbitrary binary payloads.

For shared rule behavior, CEL scoping, streaming replay, and audit logging, see [Guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md). For the general redaction model, see [Guardrail Redaction](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-redaction.md).
