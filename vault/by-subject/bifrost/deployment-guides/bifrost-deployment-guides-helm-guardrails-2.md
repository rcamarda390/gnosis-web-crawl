---
title: "Guardrails: Providers (cont. 1)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/guardrails.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Guardrails: Providers (cont. 1)."
relates_to: ["bifrost-deployment-guides-helm-guardrails", "bifrost-deployment-guides-helm-guardrails-3"]
---

# Guardrails

> Source: https://docs.getbifrost.ai/deployment-guides/helm/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Guardrails: Providers (cont. 1).

## Providers (cont. 1)

    ```yaml theme={null}
    bifrost:
      guardrails:
        providers:
          - id: 2
            provider_name: "secrets"
            policy_name: "block-leaked-credentials"
            enabled: true
            timeout: 5
            config:
              ignored_secret_keywords:
                - "example"
                - "dummy"
                - "sample-token"
              action: "redact"
              redaction_strategy: "replace"
              redaction_mode: "logs_only"
    ```

    `ignored_secret_keywords` is optional. It suppresses a detection when the matched secret value contains one of the listed substrings. Keep these values narrow so real leaked credentials are not hidden.
  </Tab>

  <Tab title="Prompt Guardrails">
    Uses a configured Bifrost LLM provider and model to evaluate text against a natural-language policy. The judge model must support Chat Completions or the Responses API; structured-output (`response_format`) support is not required. Bifrost prefers Chat Completions when the model supports both.

    ```yaml theme={null}
    bifrost:
      guardrails:
        providers:
          - id: 3
            provider_name: "prompt-guardrail"
            policy_name: "block-medical-diagnoses"
            enabled: true
            timeout: 30
            config:
              judge_provider: "openai"
              judge_model: "gpt-4o-mini"
              rule: "Block responses that provide a definitive medical diagnosis for an individual."
              max_output_tokens: 1000
    ```

    Prompt Guardrails returns binary allow or block decisions. It adds judge-model latency and token cost, and it does not inspect image pixels or binary files. See [Prompt Guardrails](/enterprise/guardrails/prompt-guardrails) for model requirements, verification, failure behavior, and policy-writing guidance.
  </Tab>

## Providers (cont. 2)

  <Tab title="Presidio">
    Calls a Microsoft Presidio Analyzer service for PII detection. Use `action: "redact"` to apply Bifrost-managed redaction to Presidio findings.

    ```yaml theme={null}
    bifrost:
      guardrails:
        providers:
          - id: 3
            provider_name: "presidio"
            policy_name: "presidio-pii-redaction"
            enabled: true
            timeout: 10
            config:
              analyzer_url: "https://presidio.company.com"
              api_key: "env.PRESIDIO_API_KEY"
              language: "en"
              score_threshold: 0.75
              entities:
                - "EMAIL_ADDRESS"
                - "PHONE_NUMBER"
                - "PERSON"
              action: "redact"
              redaction_strategy: "replace"
              redaction_mode: "runtime_reversible"
    ```

    See [Microsoft Presidio](/integrations/guardrails/presidio) for provider setup details.
  </Tab>

  <Tab title="Azure AI Language PII">
    Calls Azure AI Language PII Entity Recognition. This is separate from Azure Content Safety and is focused on PII categories.

    ```yaml theme={null}
    bifrost:
      guardrails:
        providers:
          - id: 4
            provider_name: "azure-pii"
            policy_name: "azure-language-pii-redaction"
            enabled: true
            timeout: 10
            config:
              endpoint: "env.AZURE_LANGUAGE_ENDPOINT"
              auth_type: "api_key"
              api_key: "env.AZURE_LANGUAGE_KEY"
              language: "en"
              domain: "none"
              pii_categories:
                - "Email"
                - "PhoneNumber"
                - "USSocialSecurityNumber"
              action: "redact"
              redaction_strategy: "replace"
              redaction_mode: "runtime_reversible"
              logging_opt_out: true
    ```
