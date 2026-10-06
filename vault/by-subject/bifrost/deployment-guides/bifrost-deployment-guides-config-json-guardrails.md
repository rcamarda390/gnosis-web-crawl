---
title: "Guardrails"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Guardrails."
relates_to: ["bifrost-deployment-guides-config-json-guardrails-2"]
---

# Guardrails

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Guardrails.

> Configure content moderation and policy enforcement in config.json using guardrails_config

<Note>
  Guardrails are an **enterprise-only** feature and require the enterprise Bifrost image.
</Note>

<Note>
  Credential and endpoint fields in guardrail provider `config` blocks support `"env.VAR_NAME"` strings (e.g. `"env.AWS_SECRET_KEY"`). Bifrost resolves the value from the process environment at startup. See the [Environment Variable Support](#environment-variable-support) section for the complete per-provider field list.
</Note>

Guardrails are configured under `guardrails_config` in `config.json`. The configuration has two parts:

* **`guardrail_providers`** - the backend that performs the check. Rules link to providers by `id`.
* **`guardrail_rules`** - CEL expressions that control when and where providers are invoked.

***

## Providers

<Tabs>
  <Tab title="Regex">
    Runs entirely in-process with no external dependency. Patterns use RE2 syntax. Supports optional per-pattern flags: `i` (case-insensitive), `m` (multiline), `s` (dot-all). Each pattern can `detect_only`, `block`, or `redact`.

    ```json theme={null}
    {
      "guardrails_config": {
        "guardrail_providers": [
          {
            "id": 1,
            "provider_name": "regex",
            "policy_name": "redact-sensitive-patterns",
            "enabled": true,
            "timeout": 5,
            "config": {
              "patterns": [
                {
                  "pattern": "[A-Z0-9._%+-]+@[A-Z0-9.-]+\\.[A-Z]{2,}",
                  "description": "Email address",
                  "entity_type": "EMAIL",
                  "flags": "i",
                  "action": "redact",
                  "redaction_strategy": "replace",
                  "redaction_mode": "runtime_reversible"
                },
                {
                  "pattern": "AKIA[0-9A-Z]{16}",
                  "description": "AWS access key",
                  "entity_type": "AWS_ACCESS_TOKEN",
                  "action": "redact",
                  "redaction_strategy": "replace",
                  "redaction_mode": "logs_only"
                }
              ]
            }
          }
        ]
      }
    }
    ```

    The Web UI's PII Detection template is also a `regex` provider configuration. See [Custom Regex](/enterprise/guardrails/custom-regex) for the full examples, and [Guardrail Redaction](/enterprise/guardrails/redaction) for redaction mode behavior.
  </Tab>

  <Tab title="Secrets">
    Runs entirely in-process with no external dependency. Uses the embedded default Gitleaks rules to detect leaked credentials, API keys, tokens, private keys, and similar secret-shaped values.
