---
title: "Secrets Detection: Configuration (cont. 2)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails/secrets-detection.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Secrets Detection: Configuration (cont. 2)."
relates_to: ["bifrost-enterprise-guardrails-secrets-detection", "bifrost-enterprise-guardrails-secrets-detection-4"]
---

# Secrets Detection

> Source: https://docs.getbifrost.ai/enterprise/guardrails/secrets-detection.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Secrets Detection: Configuration (cont. 2).

## Configuration (cont. 2)

  <Tab title="Helm">
    ```yaml theme={null}
    bifrost:
      guardrails:
        providers:
          - id: 10
            provider_name: "secrets"
            policy_name: "block-leaked-credentials"
            enabled: true
            timeout: 5
            config:
              ignored_secret_keywords:
                - "example"
                - "dummy"
                - "sample-token"
              action: "redact"
              redaction_strategy: "replace"
              redaction_mode: "logs_only"

        rules:
          - id: 101
            name: "block-secrets-in-prompts"
            description: "Block prompts that contain leaked credentials"
            enabled: true
            cel_expression: 'headers["x-bf-env"] == "production"'
            query:
              combinator: "and"
              rules:
                - field: "headers"
                  operator: "="
                  value: "x-bf-env:production"
                  valueSource: "value"
            apply_to: "input"
            sampling_rate: 100
            timeout: 10
            provider_config_ids: [10]
    ```
  </Tab>
</Tabs>

## False-Positive Allowlist

The `ignored_secret_keywords` setting is a list of substrings that should suppress known false positives.

Bifrost normalizes these values by trimming whitespace, lowercasing them, deduplicating them, and sorting them before loading the Gitleaks detector. A finding is skipped when the detected secret value contains one of those substrings.

Use this for stable test fixtures or placeholder values such as `example`, `dummy`, or a known internal sample-token prefix. Keep it narrow. A broad allowlist entry can hide real leaked credentials.

## Operational Notes

* Secrets Detection has no external network dependency.
* It uses the default Gitleaks rule set embedded in the Enterprise build.
* Its default action is `block`; set `action: "detect_only"` or `action: "redact"` to change enforcement behavior.
* Use guardrail rule `apply_to` to control whether prompts, responses, or both are scanned.
* Use rule-level `sampling_rate` if you want to evaluate only a percentage of traffic.
* Use [Custom Regex](/enterprise/guardrails/custom-regex) for organization-specific patterns or PII templates that are not credential-focused.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
