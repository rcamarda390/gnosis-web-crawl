---
title: "Prompt Guardrails: Configuration"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails/prompt-guardrails.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Prompt Guardrails: Configuration."
relates_to: ["bifrost-enterprise-guardrails-prompt-guardrails", "bifrost-enterprise-guardrails-prompt-guardrails-3"]
---

# Prompt Guardrails

> Source: https://docs.getbifrost.ai/enterprise/guardrails/prompt-guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Prompt Guardrails: Configuration.

## Configuration

<Tabs group="prompt-guardrail-config">
  <Tab title="Web UI">
    <Frame>
      <img src="https://mintcdn.com/bifrost/m_4RtwuMTh36NhoD/media/guardrails/ui-prompt-guardrail-configuration.png?fit=max&auto=format&n=m_4RtwuMTh36NhoD&q=85&s=36b98ce5abfd4ee0c52b13fe98ca6f8a" alt="Prompt Guardrail Configuration panel with judge provider, judge model, and natural-language rule fields" width="2000" height="1105" data-path="media/guardrails/ui-prompt-guardrail-configuration.png" />
    </Frame>

    1. Go to **Guardrails** > **Providers**.
    2. Select **Prompt Guardrails**.
    3. Click **Add Configuration**.
    4. Enter a descriptive **Name**.
    5. Select the **Judge Provider** and **Judge Model**.
    6. Enter the natural-language policy in **Rule**.
    7. Optionally expand **Additional Configuration** to change the system prompt, timeout, or output-token limit.
    8. Click **Verify**.
    9. Enable and save the configuration.
    10. Go to **Guardrails** > **Configuration** and attach the profile to a guardrail rule.

    <Note>
      Changing the provider, model, policy, or additional configuration invalidates the previous verification. Verify the updated configuration before enabling it.
    </Note>
  </Tab>

  <Tab title="API">
    Create a Prompt Guardrails profile:

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/guardrails/prompt-guardrail \
      -H "Content-Type: application/json" \
      -d '{
        "name": "block-medical-diagnoses",
        "enabled": true,
        "config": {
          "judge_provider": "openai",
          "judge_model": "gpt-4o-mini",
          "rule": "Block responses that provide a definitive medical diagnosis for an individual.",
          "timeout": 30,
          "max_output_tokens": 1000
        }
      }'
    ```

    Verify the configuration before saving it:

## Configuration (cont. 1)

    ```bash theme={null}
    curl -X POST http://localhost:8080/api/guardrails/prompt-guardrail/verify \
      -H "Content-Type: application/json" \
      -d '{
        "name": "block-medical-diagnoses",
        "config": {
          "judge_provider": "openai",
          "judge_model": "gpt-4o-mini",
          "rule": "Block responses that provide a definitive medical diagnosis for an individual.",
          "timeout": 30,
          "max_output_tokens": 1000
        }
      }'
    ```

    The management API assigns the profile ID after creation. Attach the profile to a rule as `"prompt-guardrail:<id>"`; see [Creating Rules](/enterprise/guardrails#creating-rules).
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "guardrails_config": {
        "guardrail_providers": [
          {
            "id": 3,
            "provider_name": "prompt-guardrail",
            "policy_name": "block-medical-diagnoses",
            "enabled": true,
            "timeout": 30,
            "config": {
              "judge_provider": "openai",
              "judge_model": "gpt-4o-mini",
              "rule": "Block responses that provide a definitive medical diagnosis for an individual.",
              "max_output_tokens": 1000
            }
          }
        ]
      }
    }
    ```
  </Tab>

  <Tab title="Helm">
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
  </Tab>
</Tabs>
