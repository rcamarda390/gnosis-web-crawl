---
title: "Security & guardrails"
category: edge
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/edge/security.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Security & guardrails."
relates_to:
  - by-subject/bifrost/edge/bifrost-edge-security-2.md
---

# Security & guardrails

> Source: https://docs.getbifrost.ai/edge/security.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security & guardrails.

> Bifrost Edge routes AI traffic from every app through your guardrails, so PII redaction, secrets detection, content safety, and policy enforcement apply everywhere - out of the box, with the profiles you already configured.

Because Bifrost Edge routes AI traffic through your Bifrost, every [guardrail](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md) you have configured applies automatically to the AI people use on their machines. There is nothing extra to set up on the endpoint: the same rules and profiles that protect your gateway traffic now protect prompts and responses from desktop apps, browser AI, and coding agents. Configure once, and it works across every supported app.

```mermaid theme={null}
flowchart LR
    A[AI app on a machine] --> B[Bifrost Edge]
    B --> C[Bifrost guardrails<br/>PII, secrets, content safety, policy]
    C -- allowed --> D[Model provider]
    C -- blocked or redacted --> A
```

## Guardrails that apply out of the box

Your existing guardrail profiles cover Edge traffic with no additional configuration. Set them up once in [Guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md) and they take effect across the fleet.

> [card] [Secrets Detection](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-secrets-detection.md)
>
> Built-in Gitleaks-backed detection for leaked API keys, tokens, private keys, and credentials.

> [card] [Custom Regex](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-custom-regex.md)
>
> In-process regex guardrails, including the built-in PII Detection template.

> [card] [AWS Bedrock Guardrails](by-subject/bifrost/integrations/bifrost-integrations-guardrails-aws-bedrock.md)
>
> Enterprise content filtering, PII detection, and prompt attack prevention.

> [card] [Azure Content Safety](by-subject/bifrost/integrations/bifrost-integrations-guardrails-azure-content-safety.md)
>
> Multi-modal content moderation with severity-based filtering.

> [card] [Google Model Armor](by-subject/bifrost/integrations/bifrost-integrations-guardrails-google-model-armor.md)
>
> Policy enforcement for prompt injection, content safety, malicious URLs, and Sensitive Data Protection.

> [card] [CrowdStrike AIDR](by-subject/bifrost/integrations/bifrost-integrations-guardrails-crowdstrike-aidr.md)
>
> Inline AI threat detection, policy enforcement, redaction, and AIDR audit visibility.

> [card] [Gray Swan Cygnal](by-subject/bifrost/integrations/bifrost-integrations-guardrails-grayswan.md)
>
> AI safety monitoring with natural language rule definitions.

> [card] [Patronus AI](by-subject/bifrost/integrations/bifrost-integrations-guardrails-patronus-ai.md)
>
> LLM security, hallucination detection, and safety evaluation.

> [card] [Check Point's AI Agent Security](by-subject/bifrost/integrations/bifrost-integrations-guardrails-checkpoint.md)
>
> Threat detection for LLM conversations, including prompt injection and sensitive data exposure.

## Guardrails that apply out of the box (cont. 1)

> [!NOTE]
>
> Guardrails are configured in Bifrost using reusable profiles and rules. Edge does not change any of that - it simply brings more traffic under the same protection. To set up or adjust guardrails, go to [Guardrails configuration](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md).

## The same protection across every app

Whatever AI tool someone uses, the guardrail is applied before the prompt reaches a model and before the response comes back. Here is what that looks like across a few common surfaces.

### ChatGPT web

A prompt typed into ChatGPT in the browser is routed through Edge and evaluated against your guardrails. Sensitive content such as secrets or PII is caught before it leaves the machine.

A guardrail applied to a ChatGPT web prompt through Bifrost Edge

### Claude Cowork

AI activity in CoWork is governed by the same rules and profiles, keeping protection consistent across the tools your teams use day to day.

A guardrail applied to AI activity in CoWork through Bifrost Edge
