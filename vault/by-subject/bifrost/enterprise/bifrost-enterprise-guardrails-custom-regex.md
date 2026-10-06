---
title: "Custom Regex"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails/custom-regex.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Custom Regex."
relates_to: ["bifrost-enterprise-guardrails-custom-regex-2"]
---

# Custom Regex

> Source: https://docs.getbifrost.ai/enterprise/guardrails/custom-regex.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Custom Regex.

> Create in-process regex guardrails for organization-specific policies, including the built-in PII Detection template.

## Overview

**Custom Regex** is a Bifrost Enterprise guardrail provider that evaluates request and response text against regex patterns you define.

It is useful when you need a simple, local policy check without calling an external guardrail provider. Common uses include blocking organization-specific IDs, internal project names, environment-specific secrets, and PII-like text patterns.

<Note>
  Custom Regex runs in-process and uses Go's RE2-compatible regexp engine. It does not support lookaheads, lookbehinds, or backreferences. Server-side RE2 validation is authoritative.
</Note>

## How It Works

1. You create a guardrail provider with `provider_name: "regex"`.
2. You add one or more regex patterns.
3. You attach that provider to a guardrail rule.
4. The rule decides when to run the provider and whether to scan `input`, `output`, or `both`.
5. If a pattern matches, Bifrost applies that pattern's `action`: detect only, block, or redact.

Custom Regex currently evaluates text content. It does not inspect image pixels or binary file contents.

<Note>
  **Streaming output:** Delivery depends on whether the matched patterns detect, redact, or can block. See [Streaming Output Guardrails](/enterprise/guardrails#streaming-output-guardrails) for details.
</Note>

## Pattern Fields

| Field | Required | Description |
| - | - | - |
| `pattern` | Yes | RE2-compatible regex pattern |
| `description` | No | Human-readable label used in the intervention reason |
| `entity_type` | No | Redaction token to use for matches. Defaults to `description` when set, otherwise `REGEX_MATCH`. |
| `flags` | No | Optional flag or flag combination. Leave empty for no flag. |
| `action` | No | `detect_only`, `block`, or `redact`. Defaults to `block`. |
| `redaction_strategy` | No | `replace`, `mask`, or `hash`. Defaults to `replace`. Used when `action` is `redact`. |
| `redaction_mode` | No | `runtime`, `logs_only`, or `runtime_reversible`. Defaults to `runtime`. Used when `action` is `redact`. |

The Web UI exposes these flag choices:

| Flag | Meaning |
| - | - |
| None | No regex flag |
| `i` | Case-insensitive matching |
| `m` | Multiline mode |
| `s` | Dot matches newline |
| `im` | Case-insensitive + multiline |
| `is` | Case-insensitive + dot matches newline |
| `ms` | Multiline + dot matches newline |
| `ims` | Case-insensitive + multiline + dot matches newline |

## PII Detection Template

The Web UI includes a **PII Detection** template under **Add Pattern**. It pre-fills a Custom Regex configuration with common PII-like patterns:

| Description | Flags |
| - | - |
| Email address | `i` |
| US phone number | - |
| US Social Security Number | - |
| Credit-card-like number | - |
| IPv4 address | - |

The exact template patterns are shown in the `config.json` and Helm examples below.

<Warning>
  The PII Detection template is pattern-based. It is fast and transparent, but it is not semantic PII classification. Expect some false positives and false negatives, especially for international phone numbers and unformatted values. For national IDs outside the US, add your own Custom Regex patterns for the exact country and format you need to enforce.
</Warning>

## Redaction

Set a pattern's `action` to `redact` when matching text should be rewritten instead of blocked. Custom Regex supports all Bifrost-managed redaction modes:

* `runtime` redacts the live request or response and stores the redacted value in logs.
* `logs_only` leaves runtime content raw but redacts Bifrost logs and trace-export connector content.
* `runtime_reversible` redacts runtime content and logs with reversible placeholders.

For the full behavior matrix, including reveal permissions and connector export behavior, see [Guardrail Redaction](/enterprise/guardrails/redaction).
