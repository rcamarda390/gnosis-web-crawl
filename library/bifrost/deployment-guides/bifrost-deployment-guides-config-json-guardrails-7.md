---
title: "Guardrails: Azure Content Safety"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Guardrails: Azure Content Safety."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails-6.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails-8.md
---

# Guardrails

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Guardrails: Azure Content Safety.

## Azure Content Safety

| Field | Required | env.\* supported | Notes |
| - | - | - | - |
| endpoint | Yes | Yes | Azure Content Safety resource URL |
| auth_type | No | Yes | "api_key" (default) \| "default_credential" \| "entra_id" |
| api_key | Conditional | Yes | Required when auth_type="api_key" |
| client_id | Conditional | Yes | Required when auth_type="entra_id" |
| client_secret | Conditional | Yes | Required when auth_type="entra_id" |
| tenant_id | Conditional | Yes | Required when auth_type="entra_id" |
| analyze_severity_threshold | No | Yes | "low" \| "medium" \| "high" (default: "medium") |
| analyze_enabled | No | Plain only | Enable text analysis (default: true) |
| jailbreak_shield_enabled | No | Plain only | Enable jailbreak detection (default: false) |
| indirect_attack_shield_enabled | No | Plain only | Enable indirect attack detection (default: false) |
| copyright_enabled | No | Plain only | Enable copyright detection (default: false) |
| text_blocklist_enabled | No | Plain only | Enable custom blocklists (default: false) |
| scopes | No | Plain only | OAuth scopes (string array) |
| blocklist_names | No | Plain only | Blocklist names to apply (string array) |
| timeout | No | Plain only | Execution timeout in seconds |

## Microsoft Presidio

| Field | Required | env.\* supported | Notes |
| - | - | - | - |
| analyzer_url | Yes | Plain only | Presidio Analyzer base URL. Bifrost appends /analyze |
| api_key | No | Yes | Optional API key for the Analyzer service |
| language | No | Plain only | Language sent to Presidio (default: en) |
| score_threshold | No | Plain only | 0-1; minimum score to keep (default: 0.5) |
| entities | No | Plain only | Presidio entity types to detect |
| action | No | Plain only | detect_only \| block \| redact (default: detect_only) |
| redaction_strategy | No | Plain only | replace \| mask \| hash (default: replace) |
| redaction_mode | No | Plain only | runtime \| logs_only \| runtime_reversible (default: runtime) |
| timeout | No | Plain only | Execution timeout in seconds |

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
