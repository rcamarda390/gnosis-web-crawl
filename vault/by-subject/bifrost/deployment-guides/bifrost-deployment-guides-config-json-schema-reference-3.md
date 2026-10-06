---
title: "Schema Reference: `client` (cont. 2)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Schema Reference: `client` (cont. 2)."
relates_to: ["bifrost-deployment-guides-config-json-schema-reference", "bifrost-deployment-guides-config-json-schema-reference-2", "bifrost-deployment-guides-config-json-schema-reference-4"]
---

# Schema Reference

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/schema-reference.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Schema Reference: `client` (cont. 2).

## `client` (cont. 2)

| Field | Type | Default | Description |
| - | - | - | - |
| `mcp_disable_auto_tool_inject` | boolean | `false` | Disable automatic MCP tool injection |
| `async_job_result_ttl` | integer | `3600` | TTL for async job results in seconds |
| `disable_db_pings_in_health` | boolean | `false` | Exclude DB connectivity from `/health` |
| `routing_chain_max_depth` | integer | `10` | Max routing rule chain evaluation depth |
| `mcp_external_client_url` | string \| EnvVar | - | Public base URL used as `redirect_uri` against upstream MCP OAuth providers; supports `"env.MY_VAR"` |

Full documentation: [Client Configuration](/deployment-guides/config-json/client).

***

## `providers`

Keyed by provider name. Each entry contains a `keys` array and optional `network_config`, `concurrency_and_buffer_size`, `proxy_config`.

Supported provider keys: `anthropic`, `azure`, `bedrock`, `bedrock_mantle`, `cerebras`, `cohere`, `deepseek`, `gemini`, `groq`, `mistral`, `ollama`, `opencode-go`, `opencode-zen`, `openai`, `parasail`, `perplexity`, `sgl`, `vertex`, `openrouter`, `elevenlabs`, `huggingface`, `nebius`, `xai`, `replicate`, `vllm`, `runway`, `runware`, `fireworks`, `sarvam`, `wafer`, `databricks`.

Full documentation: [Provider Setup](/deployment-guides/config-json/providers).

***

## `governance`

Seeds governance resources at startup. All sub-keys are optional arrays.

| Sub-key | Description |
| - | - |
| `auth_config` | Admin username/password auth for the dashboard |
| `virtual_keys` | Scoped API tokens with provider/model allowlists |
| `budgets` | Spend caps in USD over a rolling window |
| `rate_limits` | Request and token rate limits |
| `customers` | Customer entities (attach budgets/rate limits) |
| `teams` | Team entities (attach to customers and rate limits; budgets attach to teams through `budgets[].team_id`) |
| `routing_rules` | CEL-based dynamic provider/model routing |
| `pricing_overrides` | Scoped per-model pricing overrides |
| `model_configs` | Per-model rate limit and budget configurations |
| `projects` | Projects: access gates and accounting scopes that requests opt into, with budgets divisible between members *(enterprise only)* |

Full documentation: [Governance](/deployment-guides/config-json/governance).

***

## `guardrails_config`

Enterprise-only. Two sub-keys: `guardrail_providers` (array) and `guardrail_rules` (array).

Full documentation: [Guardrails](/deployment-guides/config-json/guardrails).

***

## `alerting`

Enterprise-only. Supports `channels` (array), `rules` (array), `history_retention_days`, `evaluation_interval_seconds`, and `webhook_network`.

Full documentation: [Alerting](/deployment-guides/config-json/alerting).

***
