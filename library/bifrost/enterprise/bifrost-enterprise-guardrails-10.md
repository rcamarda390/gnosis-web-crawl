---
title: "Overview: Profile Properties"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Overview: Profile Properties."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-9.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-11.md
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Overview: Profile Properties.

## Profile Properties

| Property | Type | Required | Description |
| - | - | - | - |
| id | integer | Yes | Unique identifier for the profile |
| provider_name | string | Yes | Provider type: regex, secrets, prompt-guardrail, presidio, azure-pii, bedrock, azure, model-armor, crowdstrike-aidr, grayswan, patronus-ai, lakera, repelloai-argus, singulr-ai, noma-security, dash-security, or a10 |
| policy_name | string | Yes | Descriptive name for the policy |
| enabled | boolean | Yes | Whether the profile is active |
| timeout | integer | No | Provider call timeout in seconds. Over the API, send it inside config |
| config | object | No | Provider-specific configuration |

## Creating Profiles

> [tab] Web UI
>
> 1. Navigate to Providers
>    * Go to Guardrails > Providers
>    * Click Add Profile
>
> Create guardrail profile form
>
> 2. Select Provider Type
>    * Choose a supported Bifrost-managed or external provider
> 3. Configure Provider Settings
>    * Enter credentials and endpoint information for external providers, local settings for native providers, or the judge provider, model, and policy for Prompt Guardrails
>    * Configure provider-specific detection, decision, or transformation settings
>    * See the provider-specific page for detailed configuration
> 4. Verify and Save
>    * Click Verify and Save. Bifrost checks the configuration against the provider (credentials, endpoint, or judge model) and saves the profile only if the check passes. When you edit an existing profile, Re-verify runs the same check without saving
>    * Secrets Detection and Custom Regex have nothing external to check, so they save directly with Save Guardrail Configuration
>    * The profile is now available for linking to rules

## Creating Profiles (cont. 1)

> [tab] API
>
> Profiles are managed per provider type at /api/guardrails/{provider}, where {provider} is one of secrets, regex, prompt-guardrail, presidio, azure-pii, bedrock, azure, model-armor, crowdstrike-aidr, grayswan, patronus-ai, lakera, repelloai-argus, singulr-ai, noma-security, dash-security, or a10. The API assigns the configuration ID after creation.
>
> The request body holds name, enabled, and config, plus id when updating. Every provider setting goes inside config, including action, timeout (in seconds), and sampling_rate. List and get responses return each profile's settings flattened next to id, name, and enabled, so nest them under config again when you send an update.
>
> Create a Profile:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/guardrails/bedrock \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "PII Detection Profile",
>     "enabled": true,
>     "config": {
>       "access_key": "env.AWS_ACCESS_KEY_ID",
>       "secret_key": "env.AWS_SECRET_ACCESS_KEY",
>       "guardrail_arn": "arn:aws:bedrock:us-east-1:123456789:guardrail/abc123",
>       "guardrail_version": "1",
>       "region": "us-east-1"
>     }
>   }'
> ```
>
> List All Profiles (grouped by provider):
>
> ```bash theme={null}
> curl -X GET http://localhost:8080/api/guardrails \
>   -H "Content-Type: application/json"
>
> # Response
> [
>   {
>     "name": "regex",
>     "configs": [
>       { "id": 1, "name": "PII Detection", "enabled": true, "patterns": [...] }
>     ]
>   },
>   {
>     "name": "bedrock",
>     "configs": [
>       { "id": 2, "name": "PII Detection Profile", "enabled": true, "guardrail_arn": "...", "region": "us-east-1" }
>     ]
>   }
> ]
> ```
>
> To list only a single provider's profiles, hit the provider path directly: GET /api/guardrails/bedrock.
>
> Update a Profile:
>
> ```bash theme={null}
> curl -X PUT http://localhost:8080/api/guardrails/bedrock \
>   -H "Content-Type: application/json" \
>   -d '{

## Creating Profiles (cont. 2)

>     "id": 1,
>     "name": "PII Detection Profile",
>     "enabled": false
>   }'
> ```
>
> Delete a Profile:
>
> ```bash theme={null}
> curl -X DELETE http://localhost:8080/api/guardrails/bedrock \
>   -H "Content-Type: application/json" \
>   -d '{"id": 1}'
> ```
