---
title: "Check Point's AI Agent Security: Configure Bifrost (cont. 2)"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/checkpoint.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Check Point's AI Agent Security: Configure Bifrost (cont. 2)."
relates_to: ["bifrost-integrations-guardrails-checkpoint", "bifrost-integrations-guardrails-checkpoint-3", "bifrost-integrations-guardrails-checkpoint-5"]
---

# Check Point's AI Agent Security

> Source: https://docs.getbifrost.ai/integrations/guardrails/checkpoint.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Check Point's AI Agent Security: Configure Bifrost (cont. 2).

## Configure Bifrost (cont. 2)

  <Tab title="Helm">
    ```yaml theme={null}
    bifrost:
      guardrails:
        providers:
          - id: 25
            provider_name: "lakera"
            policy_name: "ai-agent-security-production"
            enabled: true
            timeout: 30
            config:
              api_key: "env.LAKERA_GUARD_API_KEY"
              project_id: "project-1234567890"
              base_url: "https://api.lakera.ai"
              action: "block"

        rules:
          - id: 251
            name: "ai-agent-security-all-model-input"
            description: "Screen all prompts with Check Point's AI Agent Security"
            enabled: true
            cel_expression: "true"
            apply_to: "input"
            sampling_rate: 100
            timeout: 60
            provider_config_ids: [25]
    ```
  </Tab>
</Tabs>

## Actions And Outcomes

| Bifrost action | Check Point result | Bifrost behavior |
| - | - | - |
| `block` | `flagged: false` | Allows the original content unchanged. |
| `block` | `flagged: true` | Returns HTTP `400` with `GUARDRAIL_INTERVENED`. |
| `detect_only` | Either decision | Allows traffic and records Check Point's decision and detector diagnostics. |
| `redact` | `flagged: true` with valid maskable payload spans | Applies the configured Bifrost redaction strategy and mode. |
| `redact` | `flagged: true` without safely mappable payload spans | Fails closed with `GUARDRAIL_INTERVENED`. |
| Any action | Timeout, non-2xx response, missing decision, or malformed response | Treats the provider call as failed. The rule's failure behavior determines whether traffic continues. |

For a blocked request, Bifrost includes the detector summary when Check Point returns one. In **LLM Logs**, the request is marked **Error** and shows a message such as `Blocked by Check Point's AI Agent Security: Prompt attack detected (confidence: very likely)`.

```json theme={null}
{
  "type": "guardrail_intervention",
  "status_code": 400,
  "error": {
    "type": "guardrail_intervention",
    "message": "Blocked by Check Point's AI Agent Security: Pii email detected (confidence: confident)"
  }
}
```

## Redaction Behavior

Check Point does not return a complete transformed prompt or response. For supported detectors, it returns finding locations in the optional payload. Bifrost maps those spans back to the original message text and performs the rewrite using the selected [redaction strategy and mode](/enterprise/guardrails/redaction).

Check Point documents payload locations for PII, profanity, and custom detector regular-expression matches. Other flagged detectors, such as prompt attack, can produce a policy decision without a maskable payload. In `redact` mode, Bifrost blocks those findings because allowing the original unsafe content would defeat the rule.

Bifrost also fails closed if a returned span is missing, malformed, crosses text boundaries, or cannot be mapped safely. This preserves existing block behavior for findings that cannot be transformed correctly.

<Note>
  Check Point's masking of PII in the Check Point dashboard is separate from Bifrost redaction. Dashboard masking controls how request details are displayed or stored in Check Point; it does not provide transformed content for Bifrost to forward.
</Note>

For Chat Completions and Text Completions with multiple output choices, Bifrost screens each choice independently. A blocking or unmaskable violation in any choice blocks the complete response. Maskable findings stay aligned with the choice that produced them.
