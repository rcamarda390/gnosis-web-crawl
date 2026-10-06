---
title: "Guardrails: Providers (cont. 3)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Guardrails: Providers (cont. 3)."
relates_to: ["bifrost-deployment-guides-config-json-guardrails", "bifrost-deployment-guides-config-json-guardrails-2", "bifrost-deployment-guides-config-json-guardrails-4"]
---

# Guardrails

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Guardrails: Providers (cont. 3).

## Providers (cont. 3)

    ```json theme={null}
    {
      "guardrails_config": {
        "guardrail_providers": [
          {
            "id": 4,
            "provider_name": "azure-pii",
            "policy_name": "azure-language-pii-redaction",
            "enabled": true,
            "timeout": 10,
            "config": {
              "endpoint": "env.AZURE_LANGUAGE_ENDPOINT",
              "auth_type": "api_key",
              "api_key": "env.AZURE_LANGUAGE_KEY",
              "language": "en",
              "domain": "none",
              "pii_categories": ["Email", "PhoneNumber", "USSocialSecurityNumber"],
              "action": "redact",
              "redaction_strategy": "replace",
              "redaction_mode": "runtime_reversible",
              "logging_opt_out": true
            }
          }
        ]
      }
    }
    ```

    See [Azure AI Language PII](/integrations/guardrails/azure-language-pii) for authentication modes and category filtering.
  </Tab>

  <Tab title="AWS Bedrock">
    Supports three auth modes: `keys` (static credentials), `api_key` (Bedrock API key), and `iam_role` (ambient IAM/IRSA - no explicit credentials required).

    ```json theme={null}
    {
      "guardrails_config": {
        "guardrail_providers": [
          {
            "id": 2,
            "provider_name": "bedrock",
            "policy_name": "content-filter",
            "enabled": true,
            "timeout": 15,
            "config": {
              "guardrail_arn": "env.BEDROCK_GUARDRAIL_ARN",
              "guardrail_version": "DRAFT",
              "region": "env.AWS_REGION",

              "auth_type": "keys",
              "access_key": "env.AWS_ACCESS_KEY_ID",
              "secret_key": "env.AWS_SECRET_ACCESS_KEY",
              "session_token": "env.AWS_SESSION_TOKEN"
            }
          }
        ]
      }
    }
    ```

    For `auth_type: "api_key"`:

## Providers (cont. 4)

    ```json theme={null}
    {
      "auth_type": "api_key",
      "bedrock_api_key": "env.BEDROCK_API_KEY"
    }
    ```

    For `auth_type: "iam_role"` (no credentials - uses ambient IAM):

    ```json theme={null}
    {
      "auth_type": "iam_role",
      "role_arn": "env.AWS_ROLE_ARN",
      "external_id": "env.AWS_EXTERNAL_ID",
      "session_name": "env.AWS_SESSION_NAME"
    }
    ```
  </Tab>

  <Tab title="Azure Content Safety">
    Supports three auth modes: `api_key`, `default_credential` (managed identity / Azure CLI), and `entra_id` (service principal).

    ```json theme={null}
    {
      "guardrails_config": {
        "guardrail_providers": [
          {
            "id": 3,
            "provider_name": "azure",
            "policy_name": "azure-content-safety",
            "enabled": true,
            "timeout": 10,
            "config": {
              "endpoint": "env.AZURE_CONTENT_SAFETY_ENDPOINT",

              "auth_type": "api_key",
              "api_key": "env.AZURE_CONTENT_SAFETY_KEY",

              "analyze_enabled": true,
              "analyze_severity_threshold": "medium",
              "jailbreak_shield_enabled": true,
              "indirect_attack_shield_enabled": true,
              "copyright_enabled": false,
              "text_blocklist_enabled": false,
              "blocklist_names": []
            }
          }
        ]
      }
    }
    ```

    For `auth_type: "entra_id"` (service principal):

    ```json theme={null}
    {
      "auth_type": "entra_id",
      "client_id": "env.AZURE_CLIENT_ID",
      "client_secret": "env.AZURE_CLIENT_SECRET",
      "tenant_id": "env.AZURE_TENANT_ID"
    }
    ```

    For `auth_type: "default_credential"` (managed identity / Azure CLI - no credentials needed):

    ```json theme={null}
    {
      "auth_type": "default_credential"
    }
    ```

    `analyze_severity_threshold` accepts `"low"`, `"medium"`, or `"high"`.
  </Tab>
