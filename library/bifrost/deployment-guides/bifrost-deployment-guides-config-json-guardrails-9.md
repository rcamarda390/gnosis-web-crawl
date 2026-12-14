---
title: "Guardrails: Check Point's AI Agent Security"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Guardrails: Check Point's AI Agent Security."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails-8.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails-10.md
---

# Guardrails

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Guardrails: Check Point's AI Agent Security.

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
