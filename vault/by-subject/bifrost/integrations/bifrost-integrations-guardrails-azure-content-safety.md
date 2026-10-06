---
title: "Azure Content Safety"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/azure-content-safety.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Azure Content Safety."
relates_to: ["bifrost-integrations-guardrails-azure-content-safety-2"]
---

# Azure Content Safety

> Source: https://docs.getbifrost.ai/integrations/guardrails/azure-content-safety.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Azure Content Safety.

> Integrate Azure AI Content Safety with Bifrost for multi-modal content moderation, severity-based filtering, prompt shield, and custom blocklist support.

Bifrost integrates with **Azure AI Content Safety** to provide multi-modal content moderation powered by Microsoft's advanced AI models. This page covers the configuration and capabilities of the Azure Content Safety guardrail provider.

<img src="https://mintcdn.com/bifrost/cukTMCqLBY9L8bCo/media/guardrails/azure-config-on-bifrost.png?fit=max&auto=format&n=cukTMCqLBY9L8bCo&q=85&s=d669e4ce63d6717ddb319d6b48479db8" alt="Azure Content Safety configuration form" width="3888" height="2734" data-path="media/guardrails/azure-config-on-bifrost.png" />

## Capabilities

* **Severity-Based Filtering**: 4-level severity classification (Safe, Low, Medium, High)
* **Multi-Category Detection**: Hate, sexual, violence, self-harm content
* **Prompt Shield**: Advanced jailbreak and injection detection
* **Indirect Attack Detection**: Identify hidden malicious instructions
* **Protected Material**: Detect copyrighted content (output only)
* **Custom Blocklists**: Define organization-specific blocked terms

<Note>
  **Streaming output:** When this profile is used in an `output` or `both` rule, Bifrost accumulates the stream until the model response is complete, then checks the full response. It does not check individual stream chunks. See [Streaming Output Guardrails](/enterprise/guardrails#streaming-output-guardrails) for details.
</Note>

## Configuration Fields

| Field | Type | Required | Default | Description |
| - | - | - | - | - |
| `endpoint` | string | Yes | - | Azure Content Safety endpoint URL |
| `auth_type` | enum | No | `api_key` | `api_key`, `default_credential`, or `entra_id`. |
| `api_key` | string | Conditional | - | Required when `auth_type` is `api_key`. |
| `client_id` | string | Conditional | - | Required when `auth_type` is `entra_id`. |
| `client_secret` | string | Conditional | - | Required when `auth_type` is `entra_id`. |
| `tenant_id` | string | Conditional | - | Required when `auth_type` is `entra_id`. |
| `scopes` | array | No | Azure default | OAuth scopes for token authentication. |
| `analyze_enabled` | boolean | No | true | Enable content analysis for Hate, Sexual, Violence, SelfHarm |
| `analyze_severity_threshold` | enum | No | "medium" | Severity level to trigger: `low`, `medium`, or `high` |
| `jailbreak_shield_enabled` | boolean | No | false | Enable jailbreak detection (input only) |
| `indirect_attack_shield_enabled` | boolean | No | false | Enable indirect prompt attack detection (input only) |
| `copyright_enabled` | boolean | No | false | Enable copyrighted content detection (output only) |
| `text_blocklist_enabled` | boolean | No | false | Enable custom blocklist filtering |
| `blocklist_names` | array | No | - | List of Azure blocklist names to apply |

## Collecting your API key and URL

Navigate to Azure foundry dashboard

<Frame>
  <img src="https://mintcdn.com/bifrost/QhwzFTmnYXQflIop/media/guardrails/azure-api-key.png?fit=max&auto=format&n=QhwzFTmnYXQflIop&q=85&s=ae2a51f52d520c308f2a4429ba508551" alt="Azure foundry dashboard" width="3020" height="2164" data-path="media/guardrails/azure-api-key.png" />
</Frame>

* Copy API key to use it in the Azure content moderation config form
* Copy project endpoint and use base URL as endpoint in the form. e.g. (`https://xxx-resource.services.ai.azure.com`)

## Severity Threshold Levels

| Threshold | Numeric Value | Behavior |
| - | - | - |
| `low` | 2 | Most strict - blocks severity 2 and above |
| `medium` | 4 | Balanced - blocks severity 4 and above |
| `high` | 6 | Least strict - blocks only severity 6 |
