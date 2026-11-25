---
title: "Azure AI Language PII: Configuration"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/azure-language-pii.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Azure AI Language PII: Configuration."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-azure-language-pii.md
---

# Azure AI Language PII

> Source: https://docs.getbifrost.ai/integrations/guardrails/azure-language-pii.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Azure AI Language PII: Configuration.

## Configuration

> [tab] Web UI
>
> 1. Go to Guardrails > Providers.
> 2. Select Azure AI Language PII.
> 3. Click Add Configuration.
> 4. Enter the endpoint and authentication settings.
> 5. Optionally choose PII categories, language, model version, and domain.
> 6. Choose an action. Select Redact to enable Bifrost-managed redaction.
> 7. If redacting, choose the redaction strategy and mode.
> 8. Save the configuration and attach it to a guardrail rule.

> [tab] API
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/guardrails/azure-pii \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "azure-language-pii-redaction",
>     "enabled": true,
>     "config": {
>       "endpoint": "env.AZURE_LANGUAGE_ENDPOINT",
>       "auth_type": "api_key",
>       "api_key": "env.AZURE_LANGUAGE_KEY",
>       "language": "en",
>       "domain": "none",
>       "pii_categories": ["Email", "PhoneNumber", "USSocialSecurityNumber"],
>       "action": "redact",
>       "redaction_strategy": "replace",
>       "redaction_mode": "runtime_reversible",
>       "logging_opt_out": true
>     }
>   }'
> ```

> [tab] config.json
>
> ```json theme={null}
> {
>   "guardrails_config": {
>     "guardrail_providers": [
>       {
>         "id": 31,
>         "provider_name": "azure-pii",
>         "policy_name": "azure-language-pii-redaction",
>         "enabled": true,
>         "timeout": 10,
>         "config": {
>           "endpoint": "env.AZURE_LANGUAGE_ENDPOINT",
>           "auth_type": "api_key",
>           "api_key": "env.AZURE_LANGUAGE_KEY",
>           "language": "en",
>           "domain": "none",
>           "pii_categories": ["Email", "PhoneNumber", "USSocialSecurityNumber"],
>           "action": "redact",
>           "redaction_strategy": "replace",
>           "redaction_mode": "runtime_reversible",
>           "logging_opt_out": true
>         }
>       }
>     ]
>   }
> }
> ```

## Configuration (cont. 1)

> [tab] Helm
>
> ```yaml theme={null}
> bifrost:
>   guardrails:
>     providers:
>       - id: 31
>         provider_name: "azure-pii"
>         policy_name: "azure-language-pii-redaction"
>         enabled: true
>         timeout: 10
>         config:
>           endpoint: "env.AZURE_LANGUAGE_ENDPOINT"
>           auth_type: "api_key"
>           api_key: "env.AZURE_LANGUAGE_KEY"
>           language: "en"
>           domain: "none"
>           pii_categories:
>             - "Email"
>             - "PhoneNumber"
>             - "USSocialSecurityNumber"
>           action: "redact"
>           redaction_strategy: "replace"
>           redaction_mode: "runtime_reversible"
>           logging_opt_out: true
> ```

## Authentication Modes

| auth_type | Required fields | Notes |
| - | - | - |
| api_key | endpoint, api_key | Simple key-based authentication. |
| default_credential | endpoint | Uses Azure default credentials, such as managed identity or Azure CLI credentials. |
| entra_id | endpoint, client_id, client_secret, tenant_id | Uses an Entra ID service principal. |

## Category Filters

Leave pii_categories empty to let Azure evaluate all supported categories for the selected language, model, and domain. Set pii_categories when you want a narrower policy, such as Email, PhoneNumber, or USSocialSecurityNumber.

> [!NOTE]
>
> Bifrost requires string_index_type: "UnicodeCodePoint" because Azure's returned offsets must map correctly back to Bifrost's text ranges. Other Azure string index modes are rejected during configuration validation.

## Operational Notes

* The default action is detect_only, so set action: "redact" or action: "block" when you want enforcement.
* domain: "phi" enables Azure's protected health information domain where supported by the service.
* logging_opt_out controls Azure service-side logging behavior; it is separate from Bifrost's own content logging settings.
* Redaction modes affect Bifrost runtime payloads, Bifrost logs, and trace-export connectors as described in [Guardrail Redaction](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-redaction.md).
