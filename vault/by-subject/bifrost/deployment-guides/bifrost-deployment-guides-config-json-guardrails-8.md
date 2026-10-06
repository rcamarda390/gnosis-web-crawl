---
title: "Guardrails: Gray Swan"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Guardrails: Gray Swan."
relates_to: ["bifrost-deployment-guides-config-json-guardrails", "bifrost-deployment-guides-config-json-guardrails-7", "bifrost-deployment-guides-config-json-guardrails-9"]
---

# Guardrails

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Guardrails: Gray Swan.

## Gray Swan

| Field | Required | env.\* supported | Notes |
| - | - | - | - |
| `api_key` | Yes | Yes | Gray Swan API key |
| `base_url` | No | Yes | Custom API base URL (uses Gray Swan default if unset) |
| `reasoning_mode` | No | Yes | `"standard"` \| `"fast"` \| `"off"` (default: `"standard"`) |
| `violation_threshold` | No | **Plain only** | `0.0`–`1.0`; higher = more permissive (default: `0.5`) |
| `policy_id` | Yes | **Plain only** | Required Gray Swan policy ID string |
| `policy_ids` | No | **Plain only** | Multiple policy IDs (string array) |
| `rules` | No | **Plain only** | Inline rule map (`{ "rule_name": "description" }`) |
| `timeout` | No | **Plain only** | Execution timeout in seconds |

## Check Point's AI Agent Security

| Field | Required | env.\* supported | Notes |
| - | - | - | - |
| `api_key` | Yes | Yes | Check Point API key |
| `project_id` | Yes | **Plain only** | Check Point project ID whose assigned policy controls screening |
| `base_url` | No | Yes | Check Point API base. Defaults to `https://api.lakera.ai` |
| `action` | No | **Plain only** | `block` \| `detect_only` \| `redact` (default: `block`) |
| `redaction_strategy` | No | **Plain only** | `replace` \| `mask` \| `hash` (default: `replace`) |
| `redaction_mode` | No | **Plain only** | `runtime` \| `logs_only` \| `runtime_reversible` (default: `runtime`) |
| `timeout` | No | **Plain only** | Provider-level execution timeout in seconds |

## Repello Argus

| Field | Required | env.\* supported | Notes |
| - | - | - | - |
| `api_key` | Yes | Yes | Repello Argus API key |
| `asset_id` | Yes | **Plain only** | Argus asset ID whose configured policies control evaluation |
| `base_url` | No | Yes | Argus SDK API base URL. Defaults to `https://argusapi.repello.ai/sdk/v1` |
| `timeout` | No | **Plain only** | Provider execution timeout in seconds |

## Singulr AI

| Field | Required | env.\* supported | Notes |
| - | - | - | - |
| `api_key` | Yes | Yes | Singulr API key |
| `application_id` | Yes | **Plain only** | Complete Application ID supplied by Singulr |
| `guardrail_id` | Yes | **Plain only** | Singulr guardrail configuration ID |
| `base_url` | No | Yes | Singulr API root. Defaults to `https://dev-app6.ai-platform.singulr.ai` |
| `timeout` | No | **Plain only** | Provider execution timeout in seconds |

## Regex

| Field | Required | env.\* supported | Notes |
| - | - | - | - |
| `patterns` | Yes | **Plain only** | Array of `{ pattern, description?, entity_type?, flags?, action?, redaction_strategy?, redaction_mode? }` objects |
| `patterns[].action` | No | **Plain only** | `detect_only` \| `block` \| `redact` (default: `block`) |
| `patterns[].redaction_strategy` | No | **Plain only** | `replace` \| `mask` \| `hash` (default: `replace`) |
| `patterns[].redaction_mode` | No | **Plain only** | `runtime` \| `logs_only` \| `runtime_reversible` (default: `runtime`) |

## Secrets

| Field | Required | env.\* supported | Notes |
| - | - | - | - |
| `ignored_secret_keywords` | No | **Plain only** | String array of substrings used to suppress known false-positive secret matches |
| `action` | No | **Plain only** | `detect_only` \| `block` \| `redact` (default: `block`) |
| `redaction_strategy` | No | **Plain only** | `replace` \| `mask` \| `hash` (default: `replace`) |
| `redaction_mode` | No | **Plain only** | `runtime` \| `logs_only` \| `runtime_reversible` (default: `runtime`) |

## Prompt Guardrails

| Field | Required | env.\* supported | Notes |
| - | - | - | - |
| `judge_provider` | Yes | **Plain only** | Configured Bifrost provider used for the judge request |
| `judge_model` | Yes | **Plain only** | Judge model; must support Chat Completions or the Responses API |
| `rule` | Yes | **Plain only** | Natural-language policy to evaluate |
| `prompt_template` | No | **Plain only** | Custom system-prompt template; must contain `{{rule}}` and must not contain `{{content}}`. Bifrost appends the required JSON output format |
| `timeout` | No | **Plain only** | Judge-request timeout in seconds (default: `30`) |
| `max_output_tokens` | No | **Plain only** | Judge response limit from `1` to `1024`, including reasoning tokens (default: `1000`) |

***
