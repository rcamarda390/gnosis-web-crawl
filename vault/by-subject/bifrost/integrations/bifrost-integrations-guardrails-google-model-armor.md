---
title: "Google Model Armor"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/google-model-armor.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Google Model Armor."
relates_to: ["bifrost-integrations-guardrails-google-model-armor-2"]
---

# Google Model Armor

> Source: https://docs.getbifrost.ai/integrations/guardrails/google-model-armor.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Google Model Armor.

> Integrate Google Cloud Model Armor with Bifrost Enterprise to inspect LLM prompts and responses, block policy violations, and apply Sensitive Data Protection de-identification.

## Overview

Bifrost Enterprise supports [**Google Cloud Model Armor**](https://docs.cloud.google.com/model-armor/overview) as a guardrail provider for LLM request and response traffic.

Use it when your safety and data protection policies are managed in Google Cloud and you want Bifrost to enforce those policies inline before prompts reach an LLM and before model responses are returned.

Google owns the Model Armor template. Bifrost owns the gateway enforcement path: it selects when to call Model Armor, sends the relevant text and optionally supported images to the template, then blocks or rewrites the Bifrost request/response based on the sanitize result.

<Note>
  **Streaming output:** When this profile is used in an `output` or `both` rule, Bifrost accumulates the stream until the model response is complete, then checks the full response. It does not check individual stream chunks. See [Streaming Output Guardrails](/enterprise/guardrails#streaming-output-guardrails) for details.
</Note>

## When To Use It

Google Model Armor is useful for:

* Blocking prompt injection and jailbreak attempts
* Screening responses for unsafe generated content
* Detecting responsible AI safety categories such as hate speech, harassment, sexually explicit content, and dangerous content
* Detecting malicious URLs in prompts or responses
* Blocking sensitive data with Sensitive Data Protection inspection
* Redacting or replacing sensitive data with Sensitive Data Protection de-identification templates
* Keeping policy configuration in Google Cloud while enforcing it at the Bifrost gateway

<Note>
  Bifrost follows the Model Armor template result. If Model Armor returns a non-mutable match, Bifrost returns `GUARDRAIL_INTERVENED`. If Model Armor returns SDP de-identified text, Bifrost applies the transformed text and allows the request or response to continue.
</Note>

## Prerequisites

* Bifrost Enterprise with the guardrails plugin enabled
* The [Model Armor API](https://console.cloud.google.com/apis/library/modelarmor.googleapis.com) enabled in your Google Cloud project
* A Model Armor template in the project and location you want to use
* Network egress from Bifrost to the Model Armor regional endpoint over HTTPS
* A Google principal with `roles/modelarmor.user` or a higher Model Armor role on the project or template

If your Model Armor template uses advanced Sensitive Data Protection (SDP), create the SDP inspect and de-identify templates before you attach them to the Model Armor template. Keep those SDP templates in the same location required by your Model Armor template configuration.

## Set Up Google Cloud

1. In the Google Cloud console, open **APIs & Services** and enable **Model Armor API**.
2. Open **Security** > **Model Armor**.
3. Create a template.
4. Note the template values Bifrost needs:
   * **Project ID**: for example `my-gcp-project`
   * **Location**: for example `us`, `eu`, or `us-central1`
   * **Template ID**: for example `bifrost-prod`
5. Grant the Bifrost runtime identity `roles/modelarmor.user` or higher:
   * Go to **IAM & Admin** > **IAM**.
   * Click **Grant access**.
   * Add the service account or user identity Bifrost will use.
   * Select **Model Armor User**.
   * Save.

For direct Google Cloud API details, see Google's [`sanitizeUserPrompt`](https://docs.cloud.google.com/model-armor/reference/rest/v1/projects.locations.templates/sanitizeUserPrompt) and [`sanitizeModelResponse`](https://docs.cloud.google.com/model-armor/reference/rest/v1/projects.locations.templates/sanitizeModelResponse) references.

## Authentication

Bifrost supports two OAuth-based Google authentication modes.

| Auth mode | Use when | Bifrost config |
| - | - | - |
| Google ADC | Bifrost should use credentials from the runtime environment | `auth_type: "default_credential"` |
| Service Account Key JSON | You want this profile to carry a specific Google service account key | `auth_type: "service_account_json"` |
