---
title: "Check Point's AI Agent Security: Redaction Behavior"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/checkpoint.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Check Point's AI Agent Security: Redaction Behavior."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-checkpoint.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-checkpoint-3.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-checkpoint-5.md
---

# Check Point's AI Agent Security

> Source: https://docs.getbifrost.ai/integrations/guardrails/checkpoint.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Check Point's AI Agent Security: Redaction Behavior.

## Redaction Behavior

Check Point does not return a complete transformed prompt or response. For supported detectors, it returns finding locations in the optional payload. Bifrost maps those spans back to the original message text and performs the rewrite using the selected [redaction strategy and mode](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-redaction.md).

Check Point documents payload locations for PII, profanity, and custom detector regular-expression matches. Other flagged detectors, such as prompt attack, can produce a policy decision without a maskable payload. In redact mode, Bifrost blocks those findings because allowing the original unsafe content would defeat the rule.

Bifrost also fails closed if a returned span is missing, malformed, crosses text boundaries, or cannot be mapped safely. This preserves existing block behavior for findings that cannot be transformed correctly.

> [!NOTE]
>
> Check Point's masking of PII in the Check Point dashboard is separate from Bifrost redaction. Dashboard masking controls how request details are displayed or stored in Check Point; it does not provide transformed content for Bifrost to forward.

For Chat Completions and Text Completions with multiple output choices, Bifrost screens each choice independently. A blocking or unmaskable violation in any choice blocks the complete response. Maskable findings stay aligned with the choice that produced them.

## Request Compatibility

| Bifrost request surface | Supported | Behavior |
| - | - | - |
| Chat Completions | Yes | Sends the retained OpenAI-style message history directly. |
| Responses API | Yes | Normalizes ordinary text and standard function calls into Check Point's message format. |
| Anthropic Messages | Yes | Normalizes ordinary message text and standard client tool use/result content into Check Point's message format. |
| Streaming requests | Yes | Screens input before the LLM call; screens output after the complete stream is buffered. |
| Direct MCP or A2A traffic | No | These proxy surfaces are not converted into Check Point guard requests. |

The earlier retained messages provide conversation context; Check Point evaluates the latest interaction rather than independently reclassifying every old turn. Set a rule's send_all_conversation_turns to false, then use max_turns_to_send to include the current input plus a chosen number of preceding turns.

For output rules, Bifrost sends the retained request conversation together with the selected model output. Earlier history is context only and is not rewritten during the output pass.

## Streaming Behavior

Input screening happens before Bifrost calls the model, including when the client requested streaming output.

For output screening, the Check Point provider requires the complete normalized conversation. Bifrost therefore buffers the full model response, calls Check Point once, and then:

* returns a guardrail intervention if Check Point blocks it;
* releases the transformed response if Bifrost can redact all findings; or
* releases the original response when the policy allows it.

This adds end-of-stream guardrail latency and means the client does not receive incremental chunks before the Check Point decision. See [Streaming Output Guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md).

## Observability

When available, Bifrost records Check Point diagnostics such as:

* flagged
* detected count and detector types
* policy IDs
* Check Point request_uuid
* number of Check Point screening requests, including per-choice output checks

Assessment summaries do not include the original matched text. Use Check Point's request UUID to correlate Bifrost diagnostics with Check Point logs.
