---
title: "Singulr AI: Configure Bifrost (cont. 2)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/singulr-ai.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Singulr AI: Configure Bifrost (cont. 2)."
relates_to: ["bifrost-integrations-guardrails-singulr-ai", "bifrost-integrations-guardrails-singulr-ai-2"]
---

# Singulr AI

> Source: https://docs.getbifrost.ai/integrations/guardrails/singulr-ai.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Singulr AI: Configure Bifrost (cont. 2).

## Configure Bifrost (cont. 2)

  <Tab title="Helm">
    ```yaml theme={null}
    bifrost:
      guardrails:
        providers:
          - id: 25
            provider_name: "singulr-ai"
            policy_name: "singulr-ai-production"
            enabled: true
            timeout: 30
            config:
              api_key: "env.SINGULR_API_KEY"
              application_id: "[APPLICATION_ID]"
              guardrail_id: "guardrail-1234567890"
              base_url: "env.SINGULR_BASE_URL"

        rules:
          - id: 251
            name: "singulr-ai-all-traffic"
            description: "Apply Singulr AI policies to prompts and completions"
            enabled: true
            cel_expression: "provider == 'openai'"
            apply_to: "both"
            sampling_rate: 100
            timeout: 60
            provider_config_ids: [25]
    ```
  </Tab>
</Tabs>

## Supported Content and Limitations

* **LLM input and output:** Singulr evaluates text-bearing request and response content. Input redaction targets the current message; output redaction targets the final assistant response.
* **Conversation context:** Bifrost can include prior conversation when evaluating input or output. Prior turns provide context but are not redaction targets.
* **Tool calls and tool results:** Singulr can block content in tool-call arguments and tool-result content, but Bifrost does not redact those fields with Singulr spans.
* **Images and files:** This integration sends text content, not image pixels, file bytes, or arbitrary binary payloads.

For shared rule behavior, CEL scoping, streaming replay, and audit logging, see [Guardrails](/enterprise/guardrails). For the general redaction model, see [Guardrail Redaction](/enterprise/guardrails/redaction).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
