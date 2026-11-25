---
title: "Redaction Modes"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails/redaction.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Redaction Modes."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-redaction-2.md
---

# Redaction Modes

> Source: https://docs.getbifrost.ai/enterprise/guardrails/redaction.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Redaction Modes.

> Configure Bifrost-managed guardrail redaction for runtime payloads, Bifrost logs, and trace-export connectors.

## Overview

Guardrail redaction lets Bifrost rewrite sensitive text detected by supported guardrail providers instead of only detecting or blocking it.

Bifrost applies span-based runtime redaction for:

* [Custom Regex](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-custom-regex.md)
* [Secrets Detection](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-secrets-detection.md)
* [Microsoft Presidio](by-subject/bifrost/integrations/bifrost-integrations-guardrails-presidio.md)
* [Azure AI Language PII](by-subject/bifrost/integrations/bifrost-integrations-guardrails-azure-language-pii.md)
* [Check Point's AI Agent Security](by-subject/bifrost/integrations/bifrost-integrations-guardrails-checkpoint.md)
* [Singulr AI](by-subject/bifrost/integrations/bifrost-integrations-guardrails-singulr-ai.md)
* [Noma Security](by-subject/bifrost/integrations/bifrost-integrations-guardrails-noma-security.md)

Providers return findings with ranges and entity types such as EMAIL, PHONE_NUMBER, AWS_ACCESS_TOKEN, or a custom regex entity_type. For providers with Bifrost redaction controls, Bifrost applies the configured action, strategy, and mode. Singulr chooses the action in its own policy configuration; Bifrost applies its valid redaction spans with fixed runtime replacement. Noma chooses when to mask in its Runtime Protection profile. Instead of ranges, it reports the flagged values, and Bifrost applies the configured strategy and mode to every verbatim occurrence of each value.

> [!NOTE]
>
> Redaction only applies to text that a guardrail provider detects. If a provider does not detect a value, Bifrost cannot redact that value in runtime payloads, logs, or connector exports.

## Bifrost-Managed vs Provider-Managed Rewrites

Bifrost-managed redaction is different from provider-managed transformation.

* Bifrost-managed redaction means the guardrail provider returns findings, and Bifrost applies the replacement using redaction_strategy and redaction_mode.
* Provider-managed transformation means an external guardrail provider returns already-transformed text for Bifrost to apply.

Only one rewrite owner can apply to a given request or response phase. If the same phase produces both provider-managed transformed text and Bifrost-managed redaction findings, Bifrost fails closed with a guardrail intervention instead of trying to merge the two rewritten outputs. Bifrost also rejects multiple provider-managed transformed outputs for the same phase because the final replacement would be ambiguous.

Detection-only and blocking guardrails can still run alongside Bifrost-managed redaction. The restriction applies when more than one guardrail path attempts to rewrite the same input or output content.

Check Point's AI Agent Security uses Bifrost-managed redaction, but its response shape is different from a local detector. Check Point returns optional message-content spans for supported findings, and Bifrost maps those spans back to the original text before applying the configured strategy and mode. Check Point documents maskable payload spans for PII, profanity, and custom regular-expression detectors. A flagged Check Point result without safely mappable spans fails closed instead of forwarding the original content.

Singulr AI uses Singulr-controlled, Bifrost-applied redaction. It selects allow, block, or redact in its own policy configuration. For a redact decision, it returns spans and Bifrost validates then applies fixed runtime replacement to the matching request or response text. Singulr profiles do not expose Bifrost action, strategy, or mode settings. A missing or unsafe span fails closed instead of forwarding the original content.
