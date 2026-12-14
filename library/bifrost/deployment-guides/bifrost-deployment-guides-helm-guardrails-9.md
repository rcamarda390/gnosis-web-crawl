---
title: "Guardrails: Noma Security"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/guardrails.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Guardrails: Noma Security."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-guardrails.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-guardrails-8.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-guardrails-10.md
---

# Guardrails

> Source: https://docs.getbifrost.ai/deployment-guides/helm/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Guardrails: Noma Security.

## Noma Security

| Field | Required | env.\* supported | Notes |
| - | - | - | - |
| client_id | Yes | Yes | Noma client credential ID |
| client_secret | Yes | Yes | Noma client credential secret |
| application_id | No | Plain only | Noma application whose Runtime Protection profile decides each action. When empty, each request reports to an application named after its virtual key |
| base_url | No | Yes | Noma API root or broker URL. Defaults to https://api.noma.security |
| redaction_strategy | No | Plain only | replace (default), mask, or hash for masked values |
| redaction_mode | No | Plain only | runtime (default), logs_only, or runtime_reversible |
| timeout | No | Plain only | Provider execution timeout in seconds |

## Dash Security

| Field | Required | env.\* supported | Notes |
| - | - | - | - |
| base_url | Yes | Yes | Base URL of your Dash Bifrost integration, e.g. https://ddc.dashruntime.com/api/v1/bifrost/<integration_id> |
| api_key | Yes | Yes | API key of the Dash integration |
| timeout | No | Plain only | Seconds Bifrost waits for each Dash check. Defaults to 30 |

## A10 Guardrails

| Field | Required | env.\* supported | Notes |
| - | - | - | - |
| base_url | Yes | Plain only | Firewall origin (no path), e.g. https://firewall.example.com |
| client_id | Yes | Yes | A10 client ID sent as x-eag-clientid |
| timeout | No | Plain only | Provider execution timeout in seconds (default 30) |

## Regex

| Field | Required | env.\* supported | Notes |
| - | - | - | - |
| patterns | Yes | Plain only | Array of { pattern, description?, entity_type?, flags?, action?, redaction_strategy?, redaction_mode?, allowed_values? } objects |
| patterns[].action | No | Plain only | detect_only \| block \| redact (default: block) |
| patterns[].redaction_strategy | No | Plain only | replace \| mask \| hash (default: replace) |
| patterns[].redaction_mode | No | Plain only | runtime \| logs_only \| runtime_reversible (default: runtime) |
| patterns[].allowed_values | No | Plain only | Array of exact values the pattern ignores (case-insensitive, whole-match). Matches equal to one of them are not detected, blocked, or redacted |

## Secrets

| Field | Required | env.\* supported | Notes |
| - | - | - | - |
| ignored_secret_keywords | No | Plain only | String array of substrings used to suppress known false-positive secret matches |
| disabled_rules | No | Plain only | String array of rule IDs to turn off for this provider. See [Rule Overrides](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-secrets-detection.md) |
| rule_entropy | No | Plain only | Map of rule ID to an entropy threshold from 0 to 6 that replaces the rule's default; 0 turns off the entropy check |
| action | No | Plain only | detect_only \| block \| redact (default: block) |
| redaction_strategy | No | Plain only | replace \| mask \| hash (default: replace) |
| redaction_mode | No | Plain only | runtime \| logs_only \| runtime_reversible (default: runtime) |

## Prompt Guardrails

| Field | Required | env.\* supported | Notes |
| - | - | - | - |
| judge_type | No | Plain only | llm \| decision (default: llm). See [Decision Model Judges](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-prompt-guardrails.md) |
| judge_provider | Yes | Plain only | Configured Bifrost provider used for the judge request |
| judge_model | Yes | Plain only | llm: a model that supports Chat Completions or the Responses API. decision: a native decision model |
| rule | Yes | Plain only | Natural-language policy to evaluate |
| prompt_template | No | Plain only | llm only. Custom system-prompt template; must contain {{rule}} and must not contain {{content}}. Bifrost appends the required JSON output format |
| timeout | No | Plain only | Judge-request timeout in seconds (default: 30) |
| max_output_tokens | No | Plain only | llm only. Judge response limit from 1 to 1024, including reasoning tokens (default: 1000) |
| block_threshold | No | Plain only | decision only. Blocks when the violation probability is at or above this value; greater than 0 and at most 1 (default: 0.9) |
