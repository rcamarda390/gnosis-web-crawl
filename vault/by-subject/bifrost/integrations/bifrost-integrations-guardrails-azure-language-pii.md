---
title: "Azure AI Language PII"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/azure-language-pii.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Azure AI Language PII."
relates_to: ["bifrost-integrations-guardrails-azure-language-pii-2"]
---

# Azure AI Language PII

> Source: https://docs.getbifrost.ai/integrations/guardrails/azure-language-pii.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Azure AI Language PII.

> Use Azure AI Language PII detection with Bifrost Guardrails for configurable PII detection, blocking, and redaction.

## Overview

Bifrost Enterprise supports **Azure AI Language PII** as a guardrail provider for detecting personally identifiable information in request and response text.

This provider is separate from [Azure Content Safety](/integrations/guardrails/azure-content-safety). Azure Content Safety focuses on harmful content, jailbreaks, and blocklists. Azure AI Language PII focuses on PII entity recognition.

## How It Works

1. You create an Azure AI Language resource.
2. You create a Bifrost guardrail provider with `provider_name: "azure-pii"`.
3. You optionally choose PII categories, language, model version, and domain.
4. You attach the provider to one or more guardrail rules.
5. Bifrost calls Azure Language PII analysis for selected request or response text.
6. Bifrost applies the configured `action`.

Azure AI Language PII currently evaluates text content. It does not inspect image pixels or arbitrary binary file contents.

## Capabilities

* PII detection through Azure AI Language
* Category filtering with `pii_categories`
* Optional `phi` domain for protected health information scenarios
* API key, default credential, and Entra ID authentication
* `detect_only`, `block`, and `redact` actions
* Bifrost-managed redaction strategies and modes

## Configuration Fields

| Field | Type | Required | Default | Description |
| - | - | - | - | - |
| `endpoint` | string | Yes | - | Azure AI Language endpoint. Supports `env.AZURE_LANGUAGE_ENDPOINT`. |
| `auth_type` | enum | No | `api_key` | `api_key`, `default_credential`, or `entra_id`. |
| `api_key` | string | Conditional | - | Required when `auth_type` is `api_key`. Supports `env.AZURE_LANGUAGE_KEY`. |
| `client_id` | string | Conditional | - | Required when `auth_type` is `entra_id`. |
| `client_secret` | string | Conditional | - | Required when `auth_type` is `entra_id`. |
| `tenant_id` | string | Conditional | - | Required when `auth_type` is `entra_id`. |
| `scopes` | array | No | Azure default | OAuth scopes for token authentication. |
| `api_version` | string | No | `2026-05-01` | Azure Language API version. |
| `language` | string | No | `en` | Document language. |
| `model_version` | string | No | `latest` | Azure model version. |
| `domain` | enum | No | `none` | `none` or `phi`. |
| `pii_categories` | array | No | all categories | Azure PII categories to detect. |
| `action` | enum | No | `detect_only` | `detect_only`, `block`, or `redact`. |
| `redaction_strategy` | enum | No | `replace` | `replace`, `mask`, or `hash`. Used when `action` is `redact`. |
| `redaction_mode` | enum | No | `runtime` | `runtime`, `logs_only`, or `runtime_reversible`. Used when `action` is `redact`. |
| `logging_opt_out` | boolean | No | Azure default | Requests Azure not to log input text when supported by the service. |
| `string_index_type` | string | No | `UnicodeCodePoint` | Must be `UnicodeCodePoint`; other Azure offset modes are rejected. |
| `timeout` | integer | No | provider default | Provider execution timeout in seconds. |

For the full redaction behavior matrix, see [Guardrail Redaction](/enterprise/guardrails/redaction).
