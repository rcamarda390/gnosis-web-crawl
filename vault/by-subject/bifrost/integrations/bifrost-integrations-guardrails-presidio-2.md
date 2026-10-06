---
title: "Microsoft Presidio: Configuration"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/presidio.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Microsoft Presidio: Configuration."
relates_to: ["bifrost-integrations-guardrails-presidio"]
---

# Microsoft Presidio

> Source: https://docs.getbifrost.ai/integrations/guardrails/presidio.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Microsoft Presidio: Configuration.

## Configuration

<Tabs group="presidio-config">
  <Tab title="Web UI">
    1. Go to **Guardrails** > **Providers**.
    2. Select **Microsoft Presidio**.
    3. Click **Add Configuration**.
    4. Enter your Analyzer URL.
    5. Optionally set an API key, language, score threshold, and entity filters.
    6. Choose an action. Select **Redact** to enable Bifrost-managed redaction.
    7. If redacting, choose the redaction strategy and mode.
    8. Save the configuration and attach it to a guardrail rule.
  </Tab>

  <Tab title="API">
    ```bash theme={null}
    curl -X POST http://localhost:8080/api/guardrails/presidio \
      -H "Content-Type: application/json" \
      -d '{
        "name": "presidio-pii-redaction",
        "enabled": true,
        "config": {
          "analyzer_url": "https://presidio.company.com",
          "api_key": "env.PRESIDIO_API_KEY",
          "language": "en",
          "score_threshold": 0.75,
          "entities": ["EMAIL_ADDRESS", "PHONE_NUMBER", "PERSON"],
          "action": "redact",
          "redaction_strategy": "replace",
          "redaction_mode": "runtime_reversible"
        }
      }'
    ```
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "guardrails_config": {
        "guardrail_providers": [
          {
            "id": 30,
            "provider_name": "presidio",
            "policy_name": "presidio-pii-redaction",
            "enabled": true,
            "timeout": 10,
            "config": {
              "analyzer_url": "https://presidio.company.com",
              "api_key": "env.PRESIDIO_API_KEY",
              "language": "en",
              "score_threshold": 0.75,
              "entities": ["EMAIL_ADDRESS", "PHONE_NUMBER", "PERSON"],
              "action": "redact",
              "redaction_strategy": "replace",
              "redaction_mode": "runtime_reversible"
            }
          }
        ]
      }
    }
    ```
  </Tab>

## Configuration (cont. 1)

  <Tab title="Helm">
    ```yaml theme={null}
    bifrost:
      guardrails:
        providers:
          - id: 30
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
  </Tab>
</Tabs>

## Entity Filters

Leave `entities` empty to let Presidio return all entities supported by your Analyzer configuration. Set `entities` when you want a narrower policy, for example only `EMAIL_ADDRESS` and `PHONE_NUMBER`.

Bifrost can fetch supported entities from:

```text theme={null}
GET {analyzer_url}/supportedentities?language={language}
```

That entity catalog powers the multi-select experience in the UI when the configured Analyzer is reachable.

## Operational Notes

* Presidio offsets are converted into Go byte ranges before redaction.
* `score_threshold: 0` is valid and is sent explicitly to Presidio.
* The default action is `detect_only`, so set `action: "redact"` or `action: "block"` when you want enforcement.
* Redaction modes affect Bifrost runtime payloads, Bifrost logs, and trace-export connectors as described in [Guardrail Redaction](/enterprise/guardrails/redaction).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
