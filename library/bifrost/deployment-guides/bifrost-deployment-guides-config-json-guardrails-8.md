---
title: "Guardrails: Azure AI Language PII"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Guardrails: Azure AI Language PII."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails-7.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails-9.md
---

# Guardrails

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Guardrails: Azure AI Language PII.

## Azure AI Language PII

| Field | Required | env.\* supported | Notes |
| - | - | - | - |
| endpoint | Yes | Yes | Azure AI Language endpoint |
| auth_type | No | Yes | api_key \| default_credential \| entra_id (default: api_key) |
| api_key | Conditional | Yes | Required when auth_type="api_key" |
| client_id | Conditional | Yes | Required when auth_type="entra_id" |
| client_secret | Conditional | Yes | Required when auth_type="entra_id" |
| tenant_id | Conditional | Yes | Required when auth_type="entra_id" |
| scopes | No | Plain only | OAuth scopes for token authentication |
| api_version | No | Plain only | Azure Language API version (default: 2026-05-01) |
| language | No | Plain only | Document language (default: en) |
| model_version | No | Plain only | Azure model version (default: latest) |
| domain | No | Plain only | none \| phi (default: none) |
| pii_categories | No | Plain only | Azure PII categories to detect |
| action | No | Plain only | detect_only \| block \| redact (default: detect_only) |
| redaction_strategy | No | Plain only | replace \| mask \| hash (default: replace) |
| redaction_mode | No | Plain only | runtime \| logs_only \| runtime_reversible (default: runtime) |
| logging_opt_out | No | Plain only | Requests Azure not to log input text when supported |
| string_index_type | No | Plain only | Must be UnicodeCodePoint |
| timeout | No | Plain only | Execution timeout in seconds |

## Google Model Armor

| Field | Required | env.\* supported | Notes |
| - | - | - | - |
| project_id | Yes | Yes | Google Cloud project ID that owns the Model Armor template |
| location | Yes | Yes | Model Armor template location |
| template_id | Yes | Yes | Model Armor template ID |
| auth_type | No | Yes | "default_credential" (default) \| "service_account_json" |
| service_account_json | Conditional | Yes | Required when auth_type="service_account_json"; full service account key JSON or env reference |
| base_url | No | Yes | Custom endpoint or proxy. Defaults to the regional Model Armor endpoint for location |
| timeout | No | Plain only | Execution timeout in seconds |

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
