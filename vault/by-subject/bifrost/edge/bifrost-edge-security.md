---
title: "Security & guardrails"
category: edge
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/edge/security.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Security & guardrails."
relates_to: ["bifrost-edge-security-2"]
---

# Security & guardrails

> Source: https://docs.getbifrost.ai/edge/security.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Security & guardrails.

> Bifrost Edge routes AI traffic from every app through your guardrails, so PII redaction, secrets detection, content safety, and policy enforcement apply everywhere - out of the box, with the profiles you already configured.

Because Bifrost Edge routes AI traffic through your Bifrost, every [guardrail](/enterprise/guardrails) you have configured applies automatically to the AI people use on their machines. There is nothing extra to set up on the endpoint: the same rules and profiles that protect your gateway traffic now protect prompts and responses from desktop apps, browser AI, and coding agents. Configure once, and it works across every supported app.

```mermaid theme={null}
flowchart LR
    A[AI app on a machine] --> B[Bifrost Edge]
    B --> C[Bifrost guardrails<br/>PII, secrets, content safety, policy]
    C -- allowed --> D[Model provider]
    C -- blocked or redacted --> A
```

## Guardrails that apply out of the box

Your existing guardrail profiles cover Edge traffic with no additional configuration. Set them up once in [Guardrails](/enterprise/guardrails) and they take effect across the fleet.

<CardGroup cols={2}>
  <Card title="Secrets Detection" icon="key" href="/enterprise/guardrails/secrets-detection">
    Built-in Gitleaks-backed detection for leaked API keys, tokens, private keys, and credentials.
  </Card>

  <Card title="Custom Regex" icon="code" href="/enterprise/guardrails/custom-regex">
    In-process regex guardrails, including the built-in PII Detection template.
  </Card>

  <Card title="AWS Bedrock Guardrails" icon="aws" href="/integrations/guardrails/aws-bedrock">
    Enterprise content filtering, PII detection, and prompt attack prevention.
  </Card>

  <Card title="Azure Content Safety" icon="microsoft" href="/integrations/guardrails/azure-content-safety">
    Multi-modal content moderation with severity-based filtering.
  </Card>

  <Card title="Google Model Armor" icon="https://mintcdn.com/bifrost/wFrDZv1Otf3EDPGR/media/google-model-armor-card.svg?fit=max&auto=format&n=wFrDZv1Otf3EDPGR&q=85&s=d0cbdb138748c8cad7326a221bbe3a6e" href="/integrations/guardrails/google-model-armor" width="512" height="512" data-path="media/google-model-armor-card.svg">
    Policy enforcement for prompt injection, content safety, malicious URLs, and Sensitive Data Protection.
  </Card>

  <Card title="CrowdStrike AIDR" icon="https://mintcdn.com/bifrost/wFrDZv1Otf3EDPGR/media/crowdstrike-card.svg?fit=max&auto=format&n=wFrDZv1Otf3EDPGR&q=85&s=d665d7c03327b1cd2ba8f6077ba7139f" href="/integrations/guardrails/crowdstrike-aidr" width="144" height="144" data-path="media/crowdstrike-card.svg">
    Inline AI threat detection, policy enforcement, redaction, and AIDR audit visibility.
  </Card>
