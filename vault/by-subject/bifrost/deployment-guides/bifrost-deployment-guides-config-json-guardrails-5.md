---
title: "Guardrails: Providers (cont. 7)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Guardrails: Providers (cont. 7)."
relates_to: ["bifrost-deployment-guides-config-json-guardrails", "bifrost-deployment-guides-config-json-guardrails-4", "bifrost-deployment-guides-config-json-guardrails-6"]
---

# Guardrails

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Guardrails: Providers (cont. 7).

## Providers (cont. 7)

    Gray Swan requests automatically include sanitized incoming request headers in Gray Swan `metadata.headers`; no extra `config` field is required. Credential-bearing headers such as `authorization`, `x-api-key`, API-key variants, cookies, and `grayswan-api-key` are excluded, while non-sensitive context headers such as `x-request-id`, `traceparent`, `x-tenant-id`, `content-type`, and `content-length` are included when present.
  </Tab>

  <Tab title="Check Point's AI Agent Security">
    Calls the `POST /v2/guard` endpoint for Check Point's AI Agent Security with an OpenAI-style conversation. The Check Point project selects the policy; Bifrost controls whether a flagged result blocks, is recorded, or is redacted from supported payload spans.

    ```json theme={null}
    {
      "guardrails_config": {
        "guardrail_providers": [
          {
            "id": 7,
            "provider_name": "lakera",
            "policy_name": "ai-agent-security-production",
            "enabled": true,
            "timeout": 30,
            "config": {
              "api_key": "env.LAKERA_GUARD_API_KEY",
              "project_id": "project-1234567890",
              "base_url": "https://api.lakera.ai",
              "action": "redact",
              "redaction_strategy": "replace",
              "redaction_mode": "runtime_reversible"
            }
          }
        ]
      }
    }
    ```

    `base_url` is optional and defaults to `https://api.lakera.ai`. For `action: "redact"`, Check Point supplies supported message-content spans and Bifrost performs the transformation. See [Check Point's AI Agent Security](/integrations/guardrails/checkpoint) for request compatibility and fail-closed behavior.
  </Tab>

  <Tab title="Repello Argus">
    Calls Repello Argus prompt and response analysis endpoints. The configured Argus asset owns the enabled policies and their `block` or `flag` actions.

## Providers (cont. 8)

    ```json theme={null}
    {
      "guardrails_config": {
        "guardrail_providers": [
          {
            "id": 8,
            "provider_name": "repelloai-argus",
            "policy_name": "repello-argus-production",
            "enabled": true,
            "timeout": 30,
            "config": {
              "api_key": "env.REPELLO_ARGUS_API_KEY",
              "asset_id": "asset-12345678",
              "base_url": "https://argusapi.repello.ai/sdk/v1"
            }
          }
        ]
      }
    }
    ```

    `base_url` is optional and defaults to `https://argusapi.repello.ai/sdk/v1`. Repello `blocked` verdicts intervene, while `flagged` verdicts are recorded and allowed. See [Repello Argus](/integrations/guardrails/repello-argus) for setup, streaming behavior, and supported content.
  </Tab>

  <Tab title="Singulr AI">
    Calls Singulr AI's Bifrost guardrail endpoint. The Singulr policy decides whether content is allowed, blocked, or redacted. For a `redact` decision, Bifrost validates Singulr's spans and applies fixed runtime replacement.

    ```json theme={null}
    {
      "guardrails_config": {
        "guardrail_providers": [
          {
            "id": 9,
            "provider_name": "singulr-ai",
            "policy_name": "singulr-ai-production",
            "enabled": true,
            "timeout": 30,
            "config": {
              "api_key": "env.SINGULR_API_KEY",
              "application_id": "[APPLICATION_ID]",
              "guardrail_id": "guardrail-1234567890",
              "base_url": "env.SINGULR_BASE_URL"
            }
          }
        ]
      }
    }
    ```

    `base_url` is optional and defaults to `https://dev-app6.ai-platform.singulr.ai`. Bifrost appends `/api/v1/ai-gateway/bifrost`; set `base_url` only when Singulr provides a different API root. See [Singulr AI](/integrations/guardrails/singulr-ai) for setup, streaming behavior, and supported content.
  </Tab>
</Tabs>
