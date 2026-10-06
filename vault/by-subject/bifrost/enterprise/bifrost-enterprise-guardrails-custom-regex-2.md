---
title: "Custom Regex: Configuration"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails/custom-regex.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Custom Regex: Configuration."
relates_to: ["bifrost-enterprise-guardrails-custom-regex", "bifrost-enterprise-guardrails-custom-regex-3"]
---

# Custom Regex

> Source: https://docs.getbifrost.ai/enterprise/guardrails/custom-regex.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Custom Regex: Configuration.

## Configuration

<Tabs group="custom-regex-config">
  <Tab title="Web UI">
    1. Go to **Guardrails** > **Providers**.
    2. Select **Custom Regex**.
    3. Click **Add Configuration**.
    4. Set a descriptive **Name**, for example `pii-detection`.
    5. Click **Add Pattern**.
    6. Choose either **Custom regexp** or **PII Detection**.
    7. Enable the configuration and save it.
    8. Attach the configuration to a guardrail rule under **Guardrails** > **Configuration**.

    <Frame>
      <img src="https://mintcdn.com/bifrost/d0__HexvYWMO6iNf/media/pii-detection-regex.png?fit=max&auto=format&n=d0__HexvYWMO6iNf&q=85&s=b672d927c39180e188217290bb759c77" alt="PII Detection template selected from the Custom Regex pattern menu" width="3004" height="1832" data-path="media/pii-detection-regex.png" />
    </Frame>
  </Tab>

  <Tab title="API">
    Create the Custom Regex provider configuration directly with the management API. The current Enterprise backend registers guardrail provider APIs at `/api/guardrails/{provider}`; the provider type is the path segment (`regex`), and the API assigns the configuration ID after creation.

## Configuration (cont. 1)

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/guardrails/regex \
      -H "Content-Type: application/json" \
      -d '{
        "name": "pii-detection",
        "enabled": true,
        "config": {
          "timeout": 5,
          "patterns": [
            {
              "pattern": "\\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\\.[A-Z]{2,}\\b",
              "description": "Email address",
              "entity_type": "EMAIL",
              "flags": "i",
              "action": "redact",
              "redaction_strategy": "replace",
              "redaction_mode": "runtime_reversible"
            },
            {
              "pattern": "\\b(?:\\+?1[-.\\s]?)?(?:\\(?\\d{3}\\)?[-.\\s]?)\\d{3}[-.\\s]?\\d{4}\\b",
              "description": "US phone number",
              "entity_type": "PHONE_NUMBER",
              "action": "redact",
              "redaction_strategy": "replace",
              "redaction_mode": "runtime_reversible"
            },
            {
              "pattern": "\\b\\d{3}-\\d{2}-\\d{4}\\b",
              "description": "US Social Security Number",
              "entity_type": "US_SSN",
              "action": "redact",
              "redaction_strategy": "replace",
              "redaction_mode": "runtime_reversible"
            },
            {
              "pattern": "\\b(?:\\d[ -]?){13,19}\\b",
              "description": "Credit card-like number",
              "entity_type": "CREDIT_CARD",
              "action": "redact",
              "redaction_strategy": "replace",
              "redaction_mode": "runtime_reversible"
            },
            {
              "pattern": "\\b(?:25[0-5]|2[0-4]\\d|1\\d\\d|[1-9]?\\d)(?:\\.(?:25[0-5]|2[0-4]\\d|1\\d\\d|[1-9]?\\d)){3}\\b",
              "description": "IPv4 address",
              "entity_type": "IP_ADDRESS",
              "action": "redact",
              "redaction_strategy": "replace",
              "redaction_mode": "runtime_reversible"
            }
          ]
        }
      }'
    ```

## Configuration (cont. 2)

    To attach it through the API, fetch the generated ID with `GET /api/guardrails/regex`, then reference it in `selectedGuardrailProfiles` on `POST /api/guardrails/rules`.
  </Tab>
