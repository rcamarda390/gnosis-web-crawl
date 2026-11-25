---
title: "Secrets Detection: False-Positive Allowlist"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails/secrets-detection.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Secrets Detection: False-Positive Allowlist."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-secrets-detection.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-secrets-detection-4.md
---

# Secrets Detection

> Source: https://docs.getbifrost.ai/enterprise/guardrails/secrets-detection.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secrets Detection: False-Positive Allowlist.

## False-Positive Allowlist

The ignored_secret_keywords setting is a list of substrings that should suppress known false positives.

Bifrost normalizes these values by trimming whitespace, lowercasing them, deduplicating them, and sorting them before loading the Gitleaks detector. A finding is skipped when the detected secret value contains one of those substrings.

Use this for stable test fixtures or placeholder values such as example, dummy, or a known internal sample-token prefix. Keep it narrow. A broad allowlist entry can hide real leaked credentials.

## Rule Overrides

Rule overrides tune individual detection rules for one profile without affecting other profiles.

* disabled_rules turns rules off entirely.
* rule_entropy replaces a rule's entropy threshold, the minimum randomness a match needs to count as a secret. Raise it to silence identifier-like matches; lower it to catch weaker keys. Values range from 0 to 6, and 0 turns off the rule's entropy check.

```json theme={null}
"config": {
  "disabled_rules": ["aws-access-token"],
  "rule_entropy": { "generic-api-key": 4.2 }
}
```

Rule IDs are case-insensitive. Unknown IDs, duplicate IDs, and out-of-range thresholds are rejected on save, so a typo cannot leave the intended rule running unchanged. GET /api/guardrails/secrets/rules lists every rule ID with its description and default entropy.

Bifrost ships a stricter generic-api-key rule than stock Gitleaks: its default entropy threshold is 3.8 instead of 3.5, and UPPER\_SNAKE environment variable names such as ANTHROPIC_API_KEY_V2 are not reported. A rule_entropy override for generic-api-key replaces the 3.8 default.

## Operational Notes

* Secrets Detection has no external network dependency.
* It uses the default Gitleaks rule set embedded in the Enterprise build.
* Its default action is block; set action: "detect_only" or action: "redact" to change enforcement behavior.
* Use guardrail rule apply_to to control whether prompts, responses, or both are scanned.
* Use rule-level sampling_rate if you want to evaluate only a percentage of traffic.
* Use [Custom Regex](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-custom-regex.md) for organization-specific patterns or PII templates that are not credential-focused.
