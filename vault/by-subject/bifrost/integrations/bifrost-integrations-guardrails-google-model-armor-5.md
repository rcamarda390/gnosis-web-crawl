---
title: "Google Model Armor: Policy Outcomes"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/google-model-armor.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Google Model Armor: Policy Outcomes."
relates_to: ["bifrost-integrations-guardrails-google-model-armor", "bifrost-integrations-guardrails-google-model-armor-4", "bifrost-integrations-guardrails-google-model-armor-6"]
---

# Google Model Armor

> Source: https://docs.getbifrost.ai/integrations/guardrails/google-model-armor.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Google Model Armor: Policy Outcomes.

## Policy Outcomes

| Model Armor result | Bifrost behavior |
| - | - |
| `filterMatchState: "NO_MATCH_FOUND"` | Allows original content unchanged. |
| Blocking filter match, such as RAI, prompt injection, CSAM, malicious URI, or SDP inspect-only | Blocks with `GUARDRAIL_INTERVENED`. |
| SDP de-identify match with transformed text | Allows the request/response and replaces the original text with the transformed text. |
| `invocationResult: "FAILURE"`, missing `sanitizationResult`, timeout, non-2xx response, or malformed response | Treats the provider call as failed. Check Bifrost logs for the exact error. |

Bifrost records Model Armor usage metadata for logs and spans:

* Evaluated text count
* Matched text count
* Transformed text count
* Blocking filter names
* Invocation result values

## Blocked Error Response

When Google Model Armor blocks content, Bifrost returns HTTP `400` with `type: "guardrail_intervention"`.

Trimmed example:

```json theme={null}
{
  "type": "guardrail_intervention",
  "is_bifrost_error": false,
  "status_code": 400,
  "error": {
    "type": "guardrail_intervention",
    "message": "Blocked by Google Model Armor policy: matched pi_and_jailbreak"
  },
  "extra_fields": {
    "request_type": "chat_completion"
  }
}
```

If Model Armor reports a match without a specific mapped filter name, the message is:

```text theme={null}
Blocked by Google Model Armor policy
```

<Note>
  For streaming output, Bifrost holds the complete response before Model Armor evaluates it, then applies a permitted transformation before replay. This adds holdback latency and avoids evaluating incomplete tool-call arguments.
</Note>

## Troubleshooting

| Symptom | What to check |
| - | - |
| `failed to load Google default credentials` | `auth_type` is `default_credential`, but ADC is not available to the Bifrost process. Run `gcloud auth application-default login` locally, set `GOOGLE_APPLICATION_CREDENTIALS`, or attach a service account/Workload Identity to the runtime. |
| `403 Permission denied` with `modelarmor.templates.useToSanitizeUserPrompt` or `useToSanitizeModelResponse` | Grant the Bifrost principal `roles/modelarmor.user` or higher on the project or template. |
| SDP template validation fails | Confirm the SDP inspect and de-identify template names are full resource paths and are valid for the Model Armor template location. |
| Direct Google curl works, but Bifrost fails | Bifrost may be using a different identity than your shell. Check whether the profile uses ADC or service account JSON, and check the process environment of the running Bifrost server. |
| Service account JSON fails in a shell | Store it with `export GOOGLE_MODEL_ARMOR_SERVICE_ACCOUNT_JSON="$(cat key.json)"` or use `GOOGLE_APPLICATION_CREDENTIALS=/path/key.json` with ADC. |
| Base URL errors | Leave Base URL blank unless you need a proxy. Bifrost derives `https://modelarmor.LOCATION.rep.googleapis.com` from the configured location. |
| Multiple mutating guardrails match the same request | Bifrost refuses ambiguous transformed output. Use one mutating profile per rule path or make the rules mutually exclusive. |
| Google floor setting blocks or modifies behavior unexpectedly | Check Model Armor floor settings in Google Cloud. Floor settings can establish minimum policy requirements that apply below the template level. |
