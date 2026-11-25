---
title: "Secrets Detection"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails/secrets-detection.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Secrets Detection."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-secrets-detection-2.md
---

# Secrets Detection

> Source: https://docs.getbifrost.ai/enterprise/guardrails/secrets-detection.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secrets Detection.

> Detect leaked API keys, tokens, private keys, and credentials in LLM inputs and outputs with Bifrost Enterprise's built-in Gitleaks-backed guardrail.

## Overview

Secrets Detection is a Bifrost Enterprise guardrail provider that scans LLM request and response text for leaked credentials, API keys, access tokens, private keys, and other secret-shaped values.

It runs entirely inside Bifrost. You do not need to configure an external moderation service, credentials, or provider account.

> [!NOTE]
>
> Secrets Detection is for credential leakage. For personal data such as email addresses, phone numbers, SSNs, credit-card-like numbers, and IP addresses, use the [Custom Regex PII Detection template](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-custom-regex.md).

## How It Works

Bifrost uses the embedded default rules from Gitleaks v8.30.1 for the secrets guardrail provider.

At runtime:

1. You create a guardrail provider with provider_name: "secrets".
2. You attach that provider to one or more guardrail rules.
3. The rule decides when to run the provider and whether to scan input, output, or both.
4. Secrets Detection scans text blocks in the selected request/response phase.
5. If a secret is found, Bifrost applies the configured action: detect only, block, or redact.

Secrets Detection currently evaluates text content. It does not inspect image pixels or binary file contents.

By default, Secrets Detection uses action: "block" for backward compatibility. Set action: "redact" when you want Bifrost to rewrite detected secrets instead of returning a guardrail intervention.

## Redaction

Secrets Detection supports all Bifrost-managed redaction modes:

* runtime redacts the live request or response and stores the redacted value in logs.
* logs_only leaves runtime content raw but redacts Bifrost logs and trace-export connector content.
* runtime_reversible redacts runtime content and logs with reversible placeholders.

Use logs_only when you want the model call to proceed with the original text but do not want raw secrets stored in Bifrost logs or exported traces. Use runtime_reversible when runtime content should also be placeholderized.

For the full behavior matrix, including reveal permissions and connector export behavior, see [Guardrail Redaction](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-redaction.md).

## Configuration Fields

| Field | Required | Default | Description |
| - | - | - | - |
| ignored_secret_keywords | No | - | String array of substrings used to suppress known false-positive secret matches. |
| disabled_rules | No | - | Rule IDs to turn off for this profile. See Rule Overrides. |
| rule_entropy | No | - | Map of rule ID to an entropy threshold from 0 to 6 that replaces the rule's default. See Rule Overrides. |
| action | No | block | detect_only, block, or redact. |
| redaction_strategy | No | replace | replace, mask, or hash. Used when action is redact. |
| redaction_mode | No | runtime | runtime, logs_only, or runtime_reversible. Used when action is redact. |

> [!NOTE]
>
> Streaming output: Delivery depends on whether the profile detects, redacts, or can block. See [Streaming Output Guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md) for details.
