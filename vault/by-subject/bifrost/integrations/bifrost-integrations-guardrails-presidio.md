---
title: "Microsoft Presidio"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/presidio.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Microsoft Presidio."
relates_to: ["bifrost-integrations-guardrails-presidio-2"]
---

# Microsoft Presidio

> Source: https://docs.getbifrost.ai/integrations/guardrails/presidio.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Microsoft Presidio.

> Use Microsoft Presidio Analyzer with Bifrost Guardrails for configurable PII detection, blocking, and redaction.

## Overview

Bifrost Enterprise supports **Microsoft Presidio** as a guardrail provider for PII detection. Bifrost sends selected request or response text to a Presidio Analyzer service, then applies the configured action: detect, block, or redact.

Use Presidio when you want a self-hosted or privately deployed PII analyzer with configurable entity filters and score thresholds.

## How It Works

1. You deploy or provide a Presidio Analyzer endpoint.
2. You create a guardrail provider with `provider_name: "presidio"`.
3. You optionally choose Presidio entity types and a score threshold.
4. You attach the provider to one or more guardrail rules.
5. Bifrost sends text blocks to Presidio's `/analyze` endpoint.
6. Bifrost applies the configured `action`.

Presidio currently evaluates text content. It does not inspect image pixels or arbitrary binary file contents.

## Capabilities

* PII detection through Presidio Analyzer
* Optional entity filtering with `entities`
* Optional score threshold with `score_threshold`
* `detect_only`, `block`, and `redact` actions
* Bifrost-managed redaction strategies and modes
* Supported-entities lookup through the configured Analyzer service

## Configuration Fields

| Field | Type | Required | Default | Description |
| - | - | - | - | - |
| `analyzer_url` | string | Yes | - | Base URL for the Presidio Analyzer service. Bifrost appends `/analyze`. |
| `api_key` | string | No | - | Optional API key. Supports `env.PRESIDIO_API_KEY`. |
| `language` | string | No | `en` | Language sent to Presidio Analyzer. |
| `score_threshold` | number | No | `0.5` | Minimum Presidio score to keep, from `0` to `1`. |
| `entities` | array | No | all supported entities | Presidio entity types to detect. |
| `action` | enum | No | `detect_only` | `detect_only`, `block`, or `redact`. |
| `redaction_strategy` | enum | No | `replace` | `replace`, `mask`, or `hash`. Used when `action` is `redact`. |
| `redaction_mode` | enum | No | `runtime` | `runtime`, `logs_only`, or `runtime_reversible`. Used when `action` is `redact`. |
| `timeout` | integer | No | provider default | Provider execution timeout in seconds. |

For the full redaction behavior matrix, see [Guardrail Redaction](/enterprise/guardrails/redaction).
