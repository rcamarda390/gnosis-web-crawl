---
title: "Google Model Armor: Troubleshooting"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/google-model-armor.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Google Model Armor: Troubleshooting."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-google-model-armor.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-google-model-armor-4.md
---

# Google Model Armor

> Source: https://docs.getbifrost.ai/integrations/guardrails/google-model-armor.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Google Model Armor: Troubleshooting.

## Troubleshooting

| Symptom | What to check |
| - | - |
| failed to load Google default credentials | auth_type is default_credential, but ADC is not available to the Bifrost process. Run gcloud auth application-default login locally, set GOOGLE_APPLICATION_CREDENTIALS, or attach a service account/Workload Identity to the runtime. |
| 403 Permission denied with modelarmor.templates.useToSanitizeUserPrompt or useToSanitizeModelResponse | Grant the Bifrost principal roles/modelarmor.user or higher on the project or template. |
| SDP template validation fails | Confirm the SDP inspect and de-identify template names are full resource paths and are valid for the Model Armor template location. |
| Direct Google curl works, but Bifrost fails | Bifrost may be using a different identity than your shell. Check whether the profile uses ADC or service account JSON, and check the process environment of the running Bifrost server. |
| Service account JSON fails in a shell | Store it with export GOOGLE_MODEL_ARMOR_SERVICE_ACCOUNT_JSON="$(cat key.json)" or use GOOGLE_APPLICATION_CREDENTIALS=/path/key.json with ADC. |
| Base URL errors | Leave Base URL blank unless you need a proxy. Bifrost derives https://modelarmor.LOCATION.rep.googleapis.com from the configured location. |
| Multiple mutating guardrails match the same request | Bifrost refuses ambiguous transformed output. Use one mutating profile per rule path or make the rules mutually exclusive. |
| Google floor setting blocks or modifies behavior unexpectedly | Check Model Armor floor settings in Google Cloud. Floor settings can establish minimum policy requirements that apply below the template level. |

## Google Cloud References

* [Model Armor overview](https://docs.cloud.google.com/model-armor/overview)
* [Sanitize prompts and responses](https://docs.cloud.google.com/model-armor/sanitize-prompts-responses)
* [Data residency and regional endpoints](https://docs.cloud.google.com/model-armor/data-residency)
* [Model Armor IAM roles and permissions](https://docs.cloud.google.com/iam/docs/roles-permissions/modelarmor)
* [Application Default Credentials](https://docs.cloud.google.com/docs/authentication/application-default-credentials)
* [Create and delete service account keys](https://cloud.google.com/iam/docs/keys-create-delete)

For general rule and profile concepts, see [Guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md). For direct config.json setup, see [Guardrails in config.json](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-guardrails.md).
