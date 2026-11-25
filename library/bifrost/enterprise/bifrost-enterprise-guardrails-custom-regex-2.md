---
title: "Custom Regex: Allowed Values"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails/custom-regex.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Custom Regex: Allowed Values."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-custom-regex.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-custom-regex-3.md
---

# Custom Regex

> Source: https://docs.getbifrost.ai/enterprise/guardrails/custom-regex.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Custom Regex: Allowed Values.

## Allowed Values

Use Allowed values when a pattern is right in general but should skip specific known-safe strings, such as your company's support email in an email-redaction pattern.

* A match is skipped only when the entire matched text equals one of the allowed values, ignoring case. Substrings do not count: an allowed value of support@acme.com skips a match of exactly support@acme.com or Support@Acme.com, but not nosupport@acme.com.
* A pattern that captures surrounding context (for example email: x@y.com) is compared as a whole, so the bare value does not exempt it. Write patterns so they match only the value you want to allow.
* Allowed values apply to every action: detect_only, block, and redact. Other matches from the same pattern are still handled normally.
* In the Web UI, enter one value per line. Values are trimmed, lowercased, and de-duplicated on save. Commas are kept as part of a value.
* Allowed values belong to a single pattern. Other patterns in the same configuration are unaffected.

## Redaction

Set a pattern's action to redact when matching text should be rewritten instead of blocked. Custom Regex supports all Bifrost-managed redaction modes:

* runtime redacts the live request or response and stores the redacted value in logs.
* logs_only leaves runtime content raw but redacts Bifrost logs and trace-export connector content.
* runtime_reversible redacts runtime content and logs with reversible placeholders.

For the full behavior matrix, including reveal permissions and connector export behavior, see [Guardrail Redaction](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-redaction.md).

## Configuration

> [tab] Web UI
>
> 1. Go to Guardrails > Providers.
> 2. Select Custom Regex.
> 3. Click Add Configuration.
> 4. Set a descriptive Name, for example pii-detection.
> 5. Click Add Pattern.
> 6. Choose either Custom regexp or PII Detection.
> 7. Optionally, under Allowed values, list values the pattern should ignore, one per line.
> 8. Enable the configuration and save it.
>
>    Regex Guardrail Configuration panel with two redact patterns, each with an optional Allowed values field
> 9. Attach the configuration to a guardrail rule under Guardrails > Configuration.

## Configuration (cont. 1)

> [tab] API
>
> Create the Custom Regex provider configuration directly with the management API. The current Enterprise backend registers guardrail provider APIs at /api/guardrails/{provider}; the provider type is the path segment (regex), and the API assigns the configuration ID after creation.
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/guardrails/regex \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "pii-detection",
>     "enabled": true,
>     "config": {
>       "timeout": 5,
>       "patterns": [
>         {
>           "pattern": "\\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\\.[A-Z]{2,}\\b",
>           "description": "Email address",
>           "entity_type": "EMAIL",
>           "flags": "i",
>           "action": "redact",
>           "redaction_strategy": "replace",
>           "redaction_mode": "runtime_reversible",
>           "allowed_values": ["support@example.com"]
>         },
>         {
>           "pattern": "\\b(?:\\+?1[-.\\s]?)?(?:\\(?\\d{3}\\)?[-.\\s]?)\\d{3}[-.\\s]?\\d{4}\\b",
>           "description": "US phone number",
>           "entity_type": "PHONE_NUMBER",
>           "action": "redact",
>           "redaction_strategy": "replace",
>           "redaction_mode": "runtime_reversible"
>         },
>         {
>           "pattern": "\\b\\d{3}-\\d{2}-\\d{4}\\b",
>           "description": "US Social Security Number",
>           "entity_type": "US_SSN",
>           "action": "redact",
>           "redaction_strategy": "replace",
>           "redaction_mode": "runtime_reversible"
>         },
>         {
>           "pattern": "\\b(?:\\d[ -]?){13,19}\\b",
>           "description": "Credit card-like number",
>           "entity_type": "CREDIT_CARD",
>           "action": "redact",
>           "redaction_strategy": "replace",
>           "redaction_mode": "runtime_reversible"
>         },
>         {
