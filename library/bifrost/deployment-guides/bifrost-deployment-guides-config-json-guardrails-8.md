---
title: "Guardrails: CrowdStrike AIDR"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Guardrails: CrowdStrike AIDR."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails-7.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails-9.md
---

# Guardrails

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Guardrails: CrowdStrike AIDR.

## CrowdStrike AIDR

| Field | Required | env.\* supported | Notes |
| - | - | - | - |
| api_key | Yes | Yes | AIDR collector token |
| base_url | No | Yes | AIDR base URL. Defaults to https://api.crowdstrike.com/aidr/aiguard |
| app_id | No | Plain only | Application or service identifier shown in AIDR logs |
| collector_instance_id | No | Plain only | Deployment or collector instance label shown in AIDR logs |
| timeout | No | Plain only | Provider execution timeout in seconds |

## Patronus AI

| Field | Required | env.\* supported | Notes |
| - | - | - | - |
| api_key | Yes | Yes | Patronus AI API key |
| base_url | No | Yes | Custom Patronus API base URL. Defaults to https://api.patronus.ai |
| evaluators | Yes | Plain only | Array of Patronus evaluator objects |
| evaluators[].evaluator | Yes | Plain only | Patronus evaluator name, such as pii, toxicity-perspective-api, judge, or a custom evaluator ID |
| evaluators[].criteria | No | Plain only | Criteria/profile name for evaluators that require one, such as patronus:is-concise |
| evaluators[].explain_strategy | No | Plain only | never \| on-fail \| on-success \| always |
| capture | No | Plain only | none \| fails-only \| all; defaults to none |
| timeout | No | Plain only | Provider execution timeout in seconds |

## Gray Swan

| Field | Required | env.\* supported | Notes |
| - | - | - | - |
| api_key | Yes | Yes | Gray Swan API key |
| base_url | No | Yes | Custom API base URL (uses Gray Swan default if unset) |
| reasoning_mode | No | Yes | "standard" \| "fast" \| "off" (default: "standard") |
| violation_threshold | No | Plain only | 0.0–1.0; higher = more permissive (default: 0.5) |
| policy_id | Yes | Plain only | Required Gray Swan policy ID string |
| policy_ids | No | Plain only | Multiple policy IDs (string array) |
| rules | No | Plain only | Inline rule map ({ "rule_name": "description" }) |
| timeout | No | Plain only | Execution timeout in seconds |

## Check Point's AI Agent Security

| Field | Required | env.\* supported | Notes |
| - | - | - | - |
| api_key | Yes | Yes | Check Point API key |
| project_id | Yes | Plain only | Check Point project ID whose assigned policy controls screening |
| base_url | No | Yes | Check Point API base. Defaults to https://api.lakera.ai |
| action | No | Plain only | block \| detect_only \| redact (default: block) |
| redaction_strategy | No | Plain only | replace \| mask \| hash (default: replace) |
| redaction_mode | No | Plain only | runtime \| logs_only \| runtime_reversible (default: runtime) |
| timeout | No | Plain only | Provider-level execution timeout in seconds |

## Repello Argus

| Field | Required | env.\* supported | Notes |
| - | - | - | - |
| api_key | Yes | Yes | Repello Argus API key |
| asset_id | Yes | Plain only | Argus asset ID whose configured policies control evaluation |
| base_url | No | Yes | Argus SDK API base URL. Defaults to https://argusapi.repello.ai/sdk/v1 |
| timeout | No | Plain only | Provider execution timeout in seconds |

## Singulr AI

| Field | Required | env.\* supported | Notes |
| - | - | - | - |
| api_key | Yes | Yes | Singulr API key |
| application_id | Yes | Plain only | Complete Application ID supplied by Singulr |
| guardrail_id | Yes | Plain only | Singulr guardrail configuration ID |
| base_url | No | Yes | Singulr API root. Defaults to https://dev-app6.ai-platform.singulr.ai |
| timeout | No | Plain only | Provider execution timeout in seconds |
