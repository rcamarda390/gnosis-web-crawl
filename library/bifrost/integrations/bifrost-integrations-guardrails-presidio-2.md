---
title: "Microsoft Presidio: Configuration (cont. 1)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/presidio.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Microsoft Presidio: Configuration (cont. 1)."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-presidio.md
---

# Microsoft Presidio

> Source: https://docs.getbifrost.ai/integrations/guardrails/presidio.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Microsoft Presidio: Configuration (cont. 1).

## Configuration (cont. 1)

> [tab] Helm
>
> ```yaml theme={null}
> bifrost:
>   guardrails:
>     providers:
>       - id: 30
>         provider_name: "presidio"
>         policy_name: "presidio-pii-redaction"
>         enabled: true
>         timeout: 10
>         config:
>           analyzer_url: "https://presidio.company.com"
>           api_key: "env.PRESIDIO_API_KEY"
>           language: "en"
>           score_threshold: 0.75
>           entities:
>             - "EMAIL_ADDRESS"
>             - "PHONE_NUMBER"
>             - "PERSON"
>           action: "redact"
>           redaction_strategy: "replace"
>           redaction_mode: "runtime_reversible"
> ```

## Entity Filters

Leave entities empty to let Presidio return all entities supported by your Analyzer configuration. Set entities when you want a narrower policy, for example only EMAIL_ADDRESS and PHONE_NUMBER.

Bifrost can fetch supported entities from:

```text theme={null}
GET {analyzer_url}/supportedentities?language={language}
```

That entity catalog powers the multi-select experience in the UI when the configured Analyzer is reachable.

## Operational Notes

* Presidio offsets are converted into Go byte ranges before redaction.
* score_threshold: 0 is valid and is sent explicitly to Presidio.
* The default action is detect_only, so set action: "redact" or action: "block" when you want enforcement.
* Redaction modes affect Bifrost runtime payloads, Bifrost logs, and trace-export connectors as described in [Guardrail Redaction](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-redaction.md).
