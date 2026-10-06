---
title: "Azure AI Language PII: Operational Notes"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/azure-language-pii.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Azure AI Language PII: Operational Notes."
relates_to: ["bifrost-integrations-guardrails-azure-language-pii", "bifrost-integrations-guardrails-azure-language-pii-2"]
---

# Azure AI Language PII

> Source: https://docs.getbifrost.ai/integrations/guardrails/azure-language-pii.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Azure AI Language PII: Operational Notes.

## Operational Notes

* The default action is `detect_only`, so set `action: "redact"` or `action: "block"` when you want enforcement.
* `domain: "phi"` enables Azure's protected health information domain where supported by the service.
* `logging_opt_out` controls Azure service-side logging behavior; it is separate from Bifrost's own content logging settings.
* Redaction modes affect Bifrost runtime payloads, Bifrost logs, and trace-export connectors as described in [Guardrail Redaction](/enterprise/guardrails/redaction).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
