---
title: "Overview: Supported Providers (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Overview: Supported Providers (cont. 1)."
relates_to: ["bifrost-enterprise-guardrails", "bifrost-enterprise-guardrails-3"]
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Overview: Supported Providers (cont. 1).

## Supported Providers (cont. 1)

  <Card title="CrowdStrike AIDR" icon="https://mintcdn.com/bifrost/wFrDZv1Otf3EDPGR/media/crowdstrike-card.svg?fit=max&auto=format&n=wFrDZv1Otf3EDPGR&q=85&s=d665d7c03327b1cd2ba8f6077ba7139f" href="/integrations/guardrails/crowdstrike-aidr" width="144" height="144" data-path="media/crowdstrike-card.svg">
    Inline AI threat detection, policy enforcement, redaction, and AIDR audit visibility.
  </Card>

  <Card title="Gray Swan Cygnal" icon="https://mintcdn.com/bifrost/wFrDZv1Otf3EDPGR/media/grayswan-logo-card.svg?fit=max&auto=format&n=wFrDZv1Otf3EDPGR&q=85&s=63cfbb6c2927580526db47e504ae236a" href="/integrations/guardrails/grayswan" width="280" height="280" data-path="media/grayswan-logo-card.svg">
    AI safety monitoring with natural language rule definitions.
  </Card>

  <Card title="Patronus AI" icon="https://mintcdn.com/bifrost/wFrDZv1Otf3EDPGR/media/patronus-logo-card.svg?fit=max&auto=format&n=wFrDZv1Otf3EDPGR&q=85&s=7586aef02dae5425f189283e9dd3f8e5" href="/integrations/guardrails/patronus-ai" width="200" height="200" data-path="media/patronus-logo-card.svg">
    LLM security, hallucination detection, and safety evaluation.
  </Card>

  <Card title="Check Point's AI Agent Security" icon="https://mintcdn.com/bifrost/8pv_FVNILRxSx_YF/media/lakera-logo-card-v5.svg?fit=max&auto=format&n=8pv_FVNILRxSx_YF&q=85&s=10c640f72295e8792de908a925fb3263" href="/integrations/guardrails/checkpoint" width="200" height="200" data-path="media/lakera-logo-card-v5.svg">
    Threat detection for LLM conversations, including prompt injection and sensitive data exposure.
  </Card>

## Supported Providers (cont. 2)

  <Card title="Repello Argus" icon="https://mintcdn.com/bifrost/8pv_FVNILRxSx_YF/media/repello-argus-logo-card.svg?fit=max&auto=format&n=8pv_FVNILRxSx_YF&q=85&s=6e4ef56ce63039a0b27eed50bd55b223" href="/integrations/guardrails/repello-argus" width="200" height="200" data-path="media/repello-argus-logo-card.svg">
    Asset-defined AI security policies for prompt injection, sensitive data, unsafe content, and policy violations.
  </Card>

  <Card title="Singulr AI" icon="https://mintcdn.com/bifrost/odDKqO8WeQmLN-LL/media/singulr-logo-card.svg?fit=max&auto=format&n=odDKqO8WeQmLN-LL&q=85&s=60c9a5076257cbcc9ea443ea399c6391" href="/integrations/guardrails/singulr-ai" width="200" height="200" data-path="media/singulr-logo-card.svg">
    Policy-driven prompt-injection, PII, and PHI enforcement with allow, block, and span-based redaction decisions.
  </Card>
</CardGroup>

## Core Concepts

Bifrost Guardrails are built around two core concepts that work together to provide flexible and powerful content protection:

| Concept | Description |
| - | - |
| **Rules** | Custom policies defined using CEL (Common Expression Language) that determine which LLM requests or MCP tool executions to validate and when. Rules can apply to inputs, outputs, or both, and can be linked to one or more profiles for evaluation. |
| **Profiles** | Configurations for guardrail providers, including Bifrost-managed providers (Prompt Guardrails, Custom Regex, Secrets Detection) and external providers (Presidio, Azure AI Language PII, AWS Bedrock, Azure Content Safety, Google Model Armor, CrowdStrike AIDR, Gray Swan, Patronus AI, Check Point's AI Agent Security, Repello Argus, and Singulr AI). Profiles are reusable and can be shared across multiple rules. |

**How They Work Together:**

* **Profiles** define *how* content is evaluated using native Bifrost checks or external provider capabilities
* **Rules** define *when* and *what* content gets evaluated using CEL expressions
* A single rule can use multiple profiles for layered protection
* Profiles can be reused across different rules for consistency
