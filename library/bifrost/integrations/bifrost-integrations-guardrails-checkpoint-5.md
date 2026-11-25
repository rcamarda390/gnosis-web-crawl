---
title: "Check Point's AI Agent Security: Troubleshooting"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/checkpoint.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Check Point's AI Agent Security: Troubleshooting."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-checkpoint.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-checkpoint-4.md
---

# Check Point's AI Agent Security

> Source: https://docs.getbifrost.ai/integrations/guardrails/checkpoint.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Check Point's AI Agent Security: Troubleshooting.

## Troubleshooting

| Symptom | What to check |
| - | - |
| 401 or 403 from Check Point | Confirm the API key is current and available to the Bifrost process. |
| Verification fails | Confirm both required fields, network access, API base, and that the project exists and is accessible to the API key. Verification makes a normal /v2/guard request. |
| Unexpected detections | Review the policy assigned to the configured project, detector sensitivity, and the retained conversation history. |
| redact blocks instead of rewriting | Check whether the flagged detector returns payload spans. Prompt attacks and other non-maskable findings intentionally fail closed. |
| Streaming response arrives only after generation completes | This is expected for Check Point output rules because Bifrost screens the full buffered output. |
| No content can be screened | Confirm the request contains ordinary text, a standard assistant function call, or a standard tool result. Images, files, and direct MCP/A2A traffic are not included. |

## Related Documentation

* [Check Point's AI Agent Security guide](https://docs.lakera.ai/guard)
* [Check Point POST /v2/guard reference](https://docs.lakera.ai/api-reference/lakera-api/guard/screen-content)
* [Check Point's AI Agent Security overview](https://docs.lakera.ai/docs/agent-security)
* [Bifrost Guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md)
* [Bifrost Guardrail Redaction](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-redaction.md)
