---
title: "Overview: Key Features"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Overview: Key Features."
relates_to: ["bifrost-enterprise-guardrails", "bifrost-enterprise-guardrails-2", "bifrost-enterprise-guardrails-4"]
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Overview: Key Features.

## Key Features

| Feature | Description |
| - | - |
| **Multi-Provider Support** | Bifrost-managed Prompt Guardrails, Custom Regex, and Secrets Detection, plus Presidio, Azure AI Language PII, AWS Bedrock, Azure Content Safety, Google Model Armor, CrowdStrike AIDR, Gray Swan, Patronus AI, Check Point's AI Agent Security, Repello Argus, and Singulr AI integrations |
| **Dual-Stage Validation** | Guard LLM prompts and responses or MCP tool arguments and results |
| **Real-Time Processing** | Synchronous and asynchronous validation modes |
| **CEL-Based Rules** | Define custom policies using Common Expression Language |
| **Reusable Profiles** | Configure providers once, use across multiple rules |
| **Sampling Control** | Apply rules to a percentage of requests for performance tuning |
| **Automatic Remediation** | Detect, block, redact, or modify content based on policy |
| **Bifrost-Managed Redaction** | Redact runtime payloads, Bifrost logs, and trace-export connector content for supported providers |
| **Comprehensive Logging** | Detailed audit trails for compliance |

## Redaction

Supported providers can redact detected text instead of only detecting or blocking it. Bifrost supports three redaction modes:

* **Runtime** (`runtime`) redacts the live request or response and stores redacted values in logs.
* **Logs only** (`logs_only`) leaves runtime content raw but redacts Bifrost logs and trace-export connector content.
* **Runtime + reversible logs** (`runtime_reversible`) redacts runtime content and logs with reversible placeholders.

For the full behavior matrix, reveal permissions, and connector export caveats, see [Guardrail Redaction](/enterprise/guardrails/redaction).

## Navigating Guardrails in the UI

Access Guardrails from the Bifrost dashboard:

| Page | Path | Description |
| - | - | - |
| **Configuration** | Guardrails > Configuration | Manage guardrail rules and their settings |
| **Providers** | Guardrails > Providers | Configure and manage guardrail profiles |

## Guardrail Targets

Every rule has one execution target. Existing rules and rules that omit `target` default to `llm`.

| Target | Input phase | Output phase | Target-specific CEL variables |
| - | - | - | - |
| `llm` | Before the request reaches the model provider | After the model provider responds | `model`, `provider`, `params` |
| `mcp` | Before the MCP tool executes; guardrails can inspect or redact its arguments | After the tool returns; guardrails can inspect or redact its result | `mcp_client`, `mcp_tool`, `mcp_arguments` |

Both targets also expose `headers`, `virtual_key`, `customer`, `team`, and `user`. Target-specific CEL variables are intentionally isolated: an MCP rule cannot reference `model`, and an LLM rule cannot reference `mcp_tool`.
