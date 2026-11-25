---
title: "Noma Security: Supported Content and Limitations"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/noma-security.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Noma Security: Supported Content and Limitations."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-noma-security.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-noma-security-3.md
---

# Noma Security

> Source: https://docs.getbifrost.ai/integrations/guardrails/noma-security.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Noma Security: Supported Content and Limitations.

## Supported Content and Limitations

* Latest turn only: Noma evaluates the newest user message and everything after it. Earlier turns are context and are not re-evaluated, and Noma does not re-report items it already scanned in the same session. A value masked on one turn is therefore not masked again when the client replays it in later turns.
* Tool calls and tool results: Noma evaluates tool-call arguments and tool results, and Bifrost can block or mask them. The rules above cover model traffic; to guard MCP tool executions, attach the Noma profile to a separate rule with the mcp target (see [MCP Guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md)).
* System prompts and images: Noma does not evaluate system prompts or image content.
* Fallbacks: When a request falls back to another provider, Bifrost reapplies the first attempt's Noma decision instead of scanning the same content again.

For shared rule behavior, CEL scoping, and audit logging, see [Guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md). For the general redaction model, see [Guardrail Redaction](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-redaction.md).
