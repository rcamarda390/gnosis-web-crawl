---
title: "Guardrails: Secrets"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Guardrails: Secrets."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails-9.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails-11.md
---

# Guardrails

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Guardrails: Secrets.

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

## Rules

Rules are CEL expressions that fire when their condition matches. Set target to "llm" or "mcp" to select the request boundary the rule guards. The target defaults to "llm" when omitted.

For block-capable streaming output rules, stream_replay_event_interval_ms sets the delay between consecutive buffered events after the response is allowed. It defaults to 0, which sends all buffered events immediately; the dashboard initializes it to 25 when pacing is enabled. When multiple matched block-capable rules specify different positive values, Bifrost uses the largest interval.

All targets expose these request identity variables:

| Variable | Type | Description |
| - | - | - |
| headers | map<string,string> | HTTP request headers |
| virtual_key | string | Virtual key ID |
| customer | string | Customer ID |
| team | string | Team ID |
| user | string | User ID |

LLM rules additionally expose:

| Variable | Type | Description |
| - | - | - |
| model | string | Model name from the request |
| provider | string | Provider name (e.g. "openai") |
| params | map<string,string> | Query parameters |

MCP rules additionally expose:

| Variable | Type | Description |
| - | - | - |
| mcp_client | string | Name of the MCP client executing the tool |
| mcp_tool | string | Name of the MCP tool being executed |
| mcp_arguments | map<string,dyn> | Parsed tool arguments, with values preserving their JSON types |

Target-specific variables are isolated. For example, model is unavailable to MCP rules, and mcp_tool is unavailable to LLM rules.
