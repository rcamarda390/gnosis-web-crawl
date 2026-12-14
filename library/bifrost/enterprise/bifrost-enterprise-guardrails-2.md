---
title: "Overview: Core Concepts"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Overview: Core Concepts."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-3.md
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Overview: Core Concepts.

## Core Concepts

Bifrost Guardrails are built around two core concepts that work together to provide flexible and powerful content protection:

| Concept | Description |
| - | - |
| Rules | Custom policies defined using CEL (Common Expression Language) that determine which LLM requests or MCP tool executions to validate and when. Rules can apply to inputs, outputs, or both, and can be linked to one or more profiles for evaluation. |
| Profiles | Configurations for guardrail providers, including Bifrost-managed providers (Prompt Guardrails, Custom Regex, Secrets Detection) and external providers (Presidio, Azure AI Language PII, AWS Bedrock, Azure Content Safety, Google Model Armor, CrowdStrike AIDR, Gray Swan, Patronus AI, Check Point's AI Agent Security, Repello Argus, Singulr AI, Noma Security, Dash Security, and A10 Guardrails). Profiles are reusable and can be shared across multiple rules. |

How They Work Together:

* Profiles define *how* content is evaluated using native Bifrost checks or external provider capabilities
* Rules define *when* and *what* content gets evaluated using CEL expressions
* A single rule can use multiple profiles for layered protection
* Profiles can be reused across different rules for consistency

## Key Features

| Feature | Description |
| - | - |
| Multi-Provider Support | Bifrost-managed Prompt Guardrails, Custom Regex, and Secrets Detection, plus Presidio, Azure AI Language PII, AWS Bedrock, Azure Content Safety, Google Model Armor, CrowdStrike AIDR, Gray Swan, Patronus AI, Check Point's AI Agent Security, Repello Argus, Singulr AI, Noma Security, Dash Security, and A10 Guardrails integrations |
| Dual-Stage Validation | Guard LLM prompts and responses or MCP tool arguments and results |
| Real-Time Processing | Synchronous and asynchronous validation modes |
| CEL-Based Rules | Define custom policies using Common Expression Language |
| Reusable Profiles | Configure providers once, use across multiple rules |
| Sampling Control | Apply rules to a percentage of requests for performance tuning |
| Automatic Remediation | Detect, block, redact, or modify content based on policy |
| Bifrost-Managed Redaction | Redact runtime payloads, Bifrost logs, and trace-export connector content for supported providers |
| Comprehensive Logging | Detailed audit trails for compliance |

## Redaction

Supported providers can redact detected text instead of only detecting or blocking it. Bifrost supports three redaction modes:

* Runtime (runtime) redacts the live request or response and stores redacted values in logs.
* Logs only (logs_only) leaves runtime content raw but redacts Bifrost logs and trace-export connector content.
* Runtime + reversible logs (runtime_reversible) redacts runtime content and logs with reversible placeholders.

For the full behavior matrix, reveal permissions, and connector export caveats, see [Guardrail Redaction](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-redaction.md).

[Semantic caching](by-subject/bifrost/features/bifrost-features-semantic-caching.md) runs before guardrails. In semantic mode, the cache embeds the request before any guardrail inspects it, so the embedding provider receives the request as the client sent it, including content a guardrail then redacts or blocks. Direct-only caching makes no embedding call.

## Navigating Guardrails in the UI

Access Guardrails from the Bifrost dashboard:

| Page | Path | Description |
| - | - | - |
| Configuration | Guardrails > Configuration | Manage guardrail rules and their settings |
| Providers | Guardrails > Providers | Configure and manage guardrail profiles |
