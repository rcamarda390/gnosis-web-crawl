---
title: "Custom Regex: Configuration (cont. 3)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails/custom-regex.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Custom Regex: Configuration (cont. 3)."
relates_to: ["bifrost-enterprise-guardrails-custom-regex", "bifrost-enterprise-guardrails-custom-regex-2", "bifrost-enterprise-guardrails-custom-regex-4"]
---

# Custom Regex

> Source: https://docs.getbifrost.ai/enterprise/guardrails/custom-regex.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Custom Regex: Configuration (cont. 3).

## Configuration (cont. 3)

  <Tab title="config.json">
    ```json theme={null}
    {
      "guardrails_config": {
        "guardrail_providers": [
          {
            "id": 20,
            "provider_name": "regex",
            "policy_name": "pii-detection",
            "enabled": true,
            "timeout": 5,
            "config": {
              "patterns": [
                {
                  "pattern": "\\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\\.[A-Z]{2,}\\b",
                  "description": "Email address",
                  "entity_type": "EMAIL",
                  "flags": "i",
                  "action": "redact",
                  "redaction_strategy": "replace",
                  "redaction_mode": "runtime_reversible"
                },
                {
                  "pattern": "\\b(?:\\+?1[-.\\s]?)?(?:\\(?\\d{3}\\)?[-.\\s]?)\\d{3}[-.\\s]?\\d{4}\\b",
                  "description": "US phone number",
                  "entity_type": "PHONE_NUMBER",
                  "action": "redact",
                  "redaction_strategy": "replace",
                  "redaction_mode": "runtime_reversible"
                },
                {
                  "pattern": "\\b\\d{3}-\\d{2}-\\d{4}\\b",
                  "description": "US Social Security Number",
                  "entity_type": "US_SSN",
                  "action": "redact",
                  "redaction_strategy": "replace",
                  "redaction_mode": "runtime_reversible"
                },
                {
                  "pattern": "\\b(?:\\d[ -]?){13,19}\\b",
                  "description": "Credit card-like number",
                  "entity_type": "CREDIT_CARD",
                  "action": "redact",
                  "redaction_strategy": "replace",
                  "redaction_mode": "runtime_reversible"
                },
                {
                  "pattern": "\\b(?:25[0-5]|2[0-4]\\d|1\\d\\d|[1-9]?\\d)(?:\\.(?:25[0-5]|2[0-4]\\d|1\\d\\d|[1-9]?\\d)){3}\\b",
                  "description": "IPv4 address",
                  "entity_type": "IP_ADDRESS",
                  "action": "redact",
                  "redaction_strategy": "replace",
                  "redaction_mode": "runtime_reversible"
                }
              ]
            }
          }
        ],
        "guardrail_rules": [
          {
            "id": 201,
            "name": "block-pii-in-prompts",
            "description": "Block prompts containing common PII-like values",
            "enabled": true,
            "cel_expression": "headers[\"x-bf-tenant\"] == \"external\"",
            "query": {
              "combinator": "and",
              "rules": [
                {
                  "field": "headers",
                  "operator": "=",
                  "value": "x-bf-tenant:external",
                  "valueSource": "value"
                }
              ]
            },
            "apply_to": "input",
            "sampling_rate": 100,
            "timeout": 10,
            "provider_config_ids": [20]
          }
        ]
      }
    }
    ```

## Configuration (cont. 4)

  </Tab>
