---
title: "Overview"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Overview."
relates_to: ["bifrost-enterprise-guardrails-2"]
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Overview.

> Enterprise-grade content safety and security validation with Prompt Guardrails, native regex, secrets detection, Presidio, Azure AI Language PII, AWS Bedrock Guardrails, Azure Content Safety, Google Model Armor, CrowdStrike AIDR, Gray Swan Cygnal, Patronus AI, Check Point's AI Agent Security, Repello Argus, and Singulr AI.

## Overview

**Guardrails** in Bifrost provide enterprise-grade content safety, security validation, and policy enforcement for LLM traffic and MCP tool executions. The system validates inputs and outputs in real-time against your specified policies, ensuring responsible AI deployment with protection against harmful content, prompt injection, PII leakage, credential leakage, and policy violations.

<Frame>
  <img src="https://mintcdn.com/bifrost/ybRKIoKPYjpUizJp/media/guardrails/guardrails-overview.png?fit=max&auto=format&n=ybRKIoKPYjpUizJp&q=85&s=2ce9317a9410d77426bb8d56f09ee80d" alt="Guardrails overview showing rules and profiles management" width="3482" height="2106" data-path="media/guardrails/guardrails-overview.png" />
</Frame>

## Supported Providers

<CardGroup cols={2}>
  <Card title="Secrets Detection" icon="key" href="/enterprise/guardrails/secrets-detection">
    Built-in Gitleaks-backed detection for leaked API keys, tokens, private keys, and credentials.
  </Card>

  <Card title="Prompt Guardrails" icon="shield-check" href="/enterprise/guardrails/prompt-guardrails">
    LLM-as-judge enforcement for organization-specific natural-language policies.
  </Card>

  <Card title="Custom Regex" icon="code" href="/enterprise/guardrails/custom-regex">
    In-process regex guardrails, including the built-in PII Detection template.
  </Card>

  <Card title="Microsoft Presidio" icon="microsoft" href="/integrations/guardrails/presidio">
    Presidio Analyzer based PII detection, blocking, and redaction.
  </Card>

  <Card title="Azure AI Language PII" icon="microsoft" href="/integrations/guardrails/azure-language-pii">
    Azure Language PII entity recognition with configurable categories and redaction.
  </Card>

  <Card title="AWS Bedrock Guardrails" icon="aws" href="/integrations/guardrails/aws-bedrock">
    Enterprise content filtering, PII detection, and prompt attack prevention.
  </Card>

  <Card title="Azure Content Safety" icon="microsoft" href="/integrations/guardrails/azure-content-safety">
    Multi-modal content moderation with severity-based filtering.
  </Card>

  <Card title="Google Model Armor" icon="https://mintcdn.com/bifrost/wFrDZv1Otf3EDPGR/media/google-model-armor-card.svg?fit=max&auto=format&n=wFrDZv1Otf3EDPGR&q=85&s=d0cbdb138748c8cad7326a221bbe3a6e" href="/integrations/guardrails/google-model-armor" width="512" height="512" data-path="media/google-model-armor-card.svg">
    Google Cloud policy enforcement for prompt injection, content safety, malicious URLs, and Sensitive Data Protection.
  </Card>
