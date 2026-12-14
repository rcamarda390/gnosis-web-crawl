---
title: "Overview"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Overview."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-2.md
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Overview.

> Enterprise-grade content safety and security validation with Prompt Guardrails, native regex, secrets detection, Presidio, Azure AI Language PII, AWS Bedrock Guardrails, Azure Content Safety, Google Model Armor, CrowdStrike AIDR, Gray Swan Cygnal, Patronus AI, Check Point's AI Agent Security, Repello Argus, Singulr AI, Noma Security, and Dash Security.

## Overview

Guardrails in Bifrost provide enterprise-grade content safety, security validation, and policy enforcement for LLM traffic and MCP tool executions. The system validates inputs and outputs in real-time against your specified policies, ensuring responsible AI deployment with protection against harmful content, prompt injection, PII leakage, credential leakage, and policy violations.

Guardrails overview showing rules and profiles management

## Supported Providers

> [card] [Secrets Detection](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-secrets-detection.md)
>
> Built-in Gitleaks-backed detection for leaked API keys, tokens, private keys, and credentials.

> [card] [Prompt Guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-prompt-guardrails.md)
>
> LLM-as-judge enforcement for organization-specific natural-language policies.

> [card] [Custom Regex](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-custom-regex.md)
>
> In-process regex guardrails, including the built-in PII Detection template.

> [card] [Microsoft Presidio](by-subject/bifrost/integrations/bifrost-integrations-guardrails-presidio.md)
>
> Presidio Analyzer based PII detection, blocking, and redaction.

> [card] [Azure AI Language PII](by-subject/bifrost/integrations/bifrost-integrations-guardrails-azure-language-pii.md)
>
> Azure Language PII entity recognition with configurable categories and redaction.

> [card] [AWS Bedrock Guardrails](by-subject/bifrost/integrations/bifrost-integrations-guardrails-aws-bedrock.md)
>
> Enterprise content filtering, PII detection, and prompt attack prevention.

> [card] [Azure Content Safety](by-subject/bifrost/integrations/bifrost-integrations-guardrails-azure-content-safety.md)
>
> Multi-modal content moderation with severity-based filtering.

> [card] [Google Model Armor](by-subject/bifrost/integrations/bifrost-integrations-guardrails-google-model-armor.md)
>
> Google Cloud policy enforcement for prompt injection, content safety, malicious URLs, and Sensitive Data Protection.

> [card] [CrowdStrike AIDR](by-subject/bifrost/integrations/bifrost-integrations-guardrails-crowdstrike-aidr.md)
>
> Inline AI threat detection, policy enforcement, redaction, and AIDR audit visibility.

> [card] [Gray Swan Cygnal](by-subject/bifrost/integrations/bifrost-integrations-guardrails-grayswan.md)
>
> AI safety monitoring with natural language rule definitions.

> [card] [Patronus AI](by-subject/bifrost/integrations/bifrost-integrations-guardrails-patronus-ai.md)
>
> LLM security, hallucination detection, and safety evaluation.

## Supported Providers (cont. 1)

> [card] [Check Point's AI Agent Security](by-subject/bifrost/integrations/bifrost-integrations-guardrails-checkpoint.md)
>
> Threat detection for LLM conversations, including prompt injection and sensitive data exposure.

> [card] [Repello Argus](by-subject/bifrost/integrations/bifrost-integrations-guardrails-repello-argus.md)
>
> Asset-defined AI security policies for prompt injection, sensitive data, unsafe content, and policy violations.

> [card] [Singulr AI](by-subject/bifrost/integrations/bifrost-integrations-guardrails-singulr-ai.md)
>
> Policy-driven prompt-injection, PII, and PHI enforcement with allow, block, and span-based redaction decisions.

> [card] [Noma Security](by-subject/bifrost/integrations/bifrost-integrations-guardrails-noma-security.md)
>
> AI-DR runtime protection profiles that allow, alert on, mask, or block prompts, responses, and tool activity.

> [card] [Dash Security](by-subject/bifrost/integrations/bifrost-integrations-guardrails-dash-security.md)
>
> Interactions policies that monitor or block prompts, responses, and MCP tool calls, and redact prompt and response text.

> [card] [A10 Guardrails](by-subject/bifrost/integrations/bifrost-integrations-guardrails-a10.md)
>
> Firewall-enforced policies that block or rewrite prompts and completions.
