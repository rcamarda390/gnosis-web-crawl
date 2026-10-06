---
title: "CrowdStrike AIDR: Troubleshooting"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/crowdstrike-aidr.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use CrowdStrike AIDR: Troubleshooting."
relates_to: ["bifrost-integrations-guardrails-crowdstrike-aidr", "bifrost-integrations-guardrails-crowdstrike-aidr-4"]
---

# CrowdStrike AIDR

> Source: https://docs.getbifrost.ai/integrations/guardrails/crowdstrike-aidr.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use CrowdStrike AIDR: Troubleshooting.

## Troubleshooting

| Symptom | What to check |
| - | - |
| AIDR does not block a prompt | Confirm the AIDR policy action is set to block. Bifrost does not independently block on detector findings when `blocked` is false. |
| Redaction does not appear | Confirm AIDR returned `transformed: true` with `guard_output.messages`. Bifrost only rewrites content when the transformed output count matches the original text count. |
| AIDR returns `401` or `403` | Check the collector token and make sure Bifrost is using the token for the correct AIDR collector. |
| AIDR request times out | Increase the provider or rule timeout, reduce the conversation history with `maxTurnsToSend`, or narrow the CEL rule so fewer large requests are evaluated. |
| No AIDR findings are easy to correlate | Set `app_id` and `collector_instance_id`, and use Bifrost request logs/spans alongside the AIDR Findings page. |

For general rule and profile concepts, see [Guardrails](/enterprise/guardrails). For direct `config.json` setup, see [Guardrails in config.json](/deployment-guides/config-json/guardrails).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
