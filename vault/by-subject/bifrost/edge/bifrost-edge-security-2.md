---
title: "Security & guardrails: Guardrails that apply out of the box (cont. 1)"
category: edge
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/edge/security.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Security & guardrails: Guardrails that apply out of the box (cont. 1)."
relates_to: ["bifrost-edge-security"]
---

# Security & guardrails

> Source: https://docs.getbifrost.ai/edge/security.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Security & guardrails: Guardrails that apply out of the box (cont. 1).

## Guardrails that apply out of the box (cont. 1)

  <Card title="Gray Swan Cygnal" icon="https://mintcdn.com/bifrost/wFrDZv1Otf3EDPGR/media/grayswan-logo-card.svg?fit=max&auto=format&n=wFrDZv1Otf3EDPGR&q=85&s=63cfbb6c2927580526db47e504ae236a" href="/integrations/guardrails/grayswan" width="280" height="280" data-path="media/grayswan-logo-card.svg">
    AI safety monitoring with natural language rule definitions.
  </Card>

  <Card title="Patronus AI" icon="https://mintcdn.com/bifrost/wFrDZv1Otf3EDPGR/media/patronus-logo-card.svg?fit=max&auto=format&n=wFrDZv1Otf3EDPGR&q=85&s=7586aef02dae5425f189283e9dd3f8e5" href="/integrations/guardrails/patronus-ai" width="200" height="200" data-path="media/patronus-logo-card.svg">
    LLM security, hallucination detection, and safety evaluation.
  </Card>

  <Card title="Check Point's AI Agent Security" icon="https://mintcdn.com/bifrost/8pv_FVNILRxSx_YF/media/lakera-logo-card-v5.svg?fit=max&auto=format&n=8pv_FVNILRxSx_YF&q=85&s=10c640f72295e8792de908a925fb3263" href="/integrations/guardrails/checkpoint" width="200" height="200" data-path="media/lakera-logo-card-v5.svg">
    Threat detection for LLM conversations, including prompt injection and sensitive data exposure.
  </Card>
</CardGroup>

<Note>
  Guardrails are configured in Bifrost using reusable **profiles** and **rules**. Edge does not change any of that - it simply brings more traffic under the same protection. To set up or adjust guardrails, go to [Guardrails configuration](/enterprise/guardrails).
</Note>

## The same protection across every app

Whatever AI tool someone uses, the guardrail is applied before the prompt reaches a model and before the response comes back. Here is what that looks like across a few common surfaces.

### ChatGPT web

A prompt typed into ChatGPT in the browser is routed through Edge and evaluated against your guardrails. Sensitive content such as secrets or PII is caught before it leaves the machine.

<Frame>
  <img src="https://mintcdn.com/bifrost/60LFLR_6YbjQbw-C/media/edge/edge-guardrail-chatgpt.png?fit=max&auto=format&n=60LFLR_6YbjQbw-C&q=85&s=d2f7ca5806b4d276fc5f4c51307a41e3" alt="A guardrail applied to a ChatGPT web prompt through Bifrost Edge" width="3520" height="2384" data-path="media/edge/edge-guardrail-chatgpt.png" />
</Frame>

### Claude Cowork

AI activity in CoWork is governed by the same rules and profiles, keeping protection consistent across the tools your teams use day to day.

<Frame>
  <img src="https://mintcdn.com/bifrost/60LFLR_6YbjQbw-C/media/edge/edge-guardrails-cowork.png?fit=max&auto=format&n=60LFLR_6YbjQbw-C&q=85&s=86c1069c221010b89cd8e311d510be94" alt="A guardrail applied to AI activity in CoWork through Bifrost Edge" width="2956" height="2114" data-path="media/edge/edge-guardrails-cowork.png" />
</Frame>

***

## Next steps

* Configure or review your rules in [Guardrails](/enterprise/guardrails).
* Control which apps and tools are allowed in [Govern AI apps](/edge/app-governance) and [Govern MCP servers](/edge/mcp-governance).
* Roll Edge out to your fleet in [Deploy with MDM](/edge/deployment-mdm).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
