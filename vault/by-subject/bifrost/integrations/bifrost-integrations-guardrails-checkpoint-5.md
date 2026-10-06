---
title: "Check Point's AI Agent Security: Request Compatibility"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/checkpoint.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Check Point's AI Agent Security: Request Compatibility."
relates_to: ["bifrost-integrations-guardrails-checkpoint", "bifrost-integrations-guardrails-checkpoint-4"]
---

# Check Point's AI Agent Security

> Source: https://docs.getbifrost.ai/integrations/guardrails/checkpoint.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Check Point's AI Agent Security: Request Compatibility.

## Request Compatibility

| Bifrost request surface | Supported | Behavior |
| - | - | - |
| Chat Completions | Yes | Sends the retained OpenAI-style message history directly. |
| Responses API | Yes | Normalizes ordinary text and standard function calls into Check Point's message format. |
| Anthropic Messages | Yes | Normalizes ordinary message text and standard client tool use/result content into Check Point's message format. |
| Streaming requests | Yes | Screens input before the LLM call; screens output after the complete stream is buffered. |
| Direct MCP or A2A traffic | No | These proxy surfaces are not converted into Check Point guard requests. |

The earlier retained messages provide conversation context; Check Point evaluates the latest interaction rather than independently reclassifying every old turn. Set a rule's `send_all_conversation_turns` to `false`, then use `max_turns_to_send` to include the current input plus a chosen number of preceding turns.

For output rules, Bifrost sends the retained request conversation together with the selected model output. Earlier history is context only and is not rewritten during the output pass.

## Streaming Behavior

Input screening happens before Bifrost calls the model, including when the client requested streaming output.

For output screening, the Check Point provider requires the complete normalized conversation. Bifrost therefore buffers the full model response, calls Check Point once, and then:

* returns a guardrail intervention if Check Point blocks it;
* releases the transformed response if Bifrost can redact all findings; or
* releases the original response when the policy allows it.

This adds end-of-stream guardrail latency and means the client does not receive incremental chunks before the Check Point decision. See [Streaming Output Guardrails](/enterprise/guardrails#streaming-output-guardrails).

## Observability

When available, Bifrost records Check Point diagnostics such as:

* `flagged`
* detected count and detector types
* policy IDs
* Check Point `request_uuid`
* number of Check Point screening requests, including per-choice output checks

Assessment summaries do not include the original matched text. Use Check Point's request UUID to correlate Bifrost diagnostics with Check Point logs.

## Troubleshooting

| Symptom | What to check |
| - | - |
| `401` or `403` from Check Point | Confirm the API key is current and available to the Bifrost process. |
| Verification fails | Confirm both required fields, network access, API base, and that the project exists and is accessible to the API key. Verification makes a normal `/v2/guard` request. |
| Unexpected detections | Review the policy assigned to the configured project, detector sensitivity, and the retained conversation history. |
| `redact` blocks instead of rewriting | Check whether the flagged detector returns payload spans. Prompt attacks and other non-maskable findings intentionally fail closed. |
| Streaming response arrives only after generation completes | This is expected for Check Point output rules because Bifrost screens the full buffered output. |
| No content can be screened | Confirm the request contains ordinary text, a standard assistant function call, or a standard tool result. Images, files, and direct MCP/A2A traffic are not included. |

## Related Documentation

* [Check Point's AI Agent Security guide](https://docs.lakera.ai/guard)
* [Check Point `POST /v2/guard` reference](https://docs.lakera.ai/api-reference/lakera-api/guard/screen-content)
* [Check Point's AI Agent Security overview](https://docs.lakera.ai/docs/agent-security)
* [Bifrost Guardrails](/enterprise/guardrails)
* [Bifrost Guardrail Redaction](/enterprise/guardrails/redaction)

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
