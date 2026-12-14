---
title: "Dash Security: Users and Sessions"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/dash-security.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Dash Security: Users and Sessions."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-dash-security.md
  - by-subject/bifrost/integrations/bifrost-integrations-guardrails-dash-security-3.md
---

# Dash Security

> Source: https://docs.getbifrost.ai/integrations/guardrails/dash-security.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Dash Security: Users and Sessions.

## Users and Sessions

Dash links activity to a user's Dash profile through the user's email, and the Users scope of a policy applies to identified users.

* Users: Bifrost sends the email of the authenticated Bifrost user behind the request, for example a user signed in through SSO or the owner of a user-owned virtual key. When requests come from your own application, set the request's user field to the end user's email. Bifrost forwards it to Dash as the end user.
* Sessions: Bifrost sends the session it resolves for the request: the x-bf-session-id header, or else the client's own session header (for example, Claude Code's x-claude-code-session-id). Dash groups related requests into one session in AI Interactions. Without a session header, each request is its own session.

Each check also carries the virtual key, team, and customer, the model and provider, and the Bifrost request ID.

## Configuration Fields

| Field | Type | Required | Default | Description |
| - | - | - | - | - |
| base_url | string | Yes | - | Base URL of your Dash Bifrost integration, ending in the integration ID: https://ddc.dashruntime.com/api/v1/bifrost/<integration_id>. Bifrost sends checks to <base_url>/guardrail. A URL copied with /guardrail at the end also works. Supports env.DASH_BASE_URL. Changing it on a saved profile requires re-entering api_key. |
| api_key | string | Yes | - | API key of the Dash integration. Supports env.DASH_API_KEY. |
| timeout | integer | No | 30 | Seconds Bifrost waits for each Dash check. The rule's timeout still bounds the whole evaluation. |

## Configure Bifrost

> [tab] Web UI
>
> Dash Security configuration in the Bifrost Guardrails Providers screen
>
> 1. Go to Guardrails > Providers.
> 2. Select Dash Security and click Add new configuration.
> 3. Enter a descriptive Name.
> 4. Paste the Base URL and API Key of your Dash Bifrost integration.
> 5. Optionally change Timeout (seconds). It defaults to 30.
> 6. Turn on Enabled and click Verify and Save. Verification sends a sample check to Dash with the base URL and API key.
> 7. Under Guardrails > Rules, attach the saved Dash profile to an input, output, or both-phase rule, or to an MCP rule.

> [tab] API
>
> Create the Dash provider configuration with the management API:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/guardrails/dash-security \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "dash-production",
>     "enabled": true,
>     "config": {
>       "base_url": "env.DASH_BASE_URL",
>       "api_key": "env.DASH_API_KEY",
>       "timeout": 30
>     }
>   }'
> ```
>
> Fetch the generated configuration ID:
>
> ```bash theme={null}
> curl -X GET http://localhost:8080/api/guardrails/dash-security
> ```
>
> Attach it to a rule by referencing dash-security:<id> in selectedGuardrailProfiles:
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/guardrails/rules \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "dash-all-traffic",
>     "description": "Apply Dash Security policies to prompts and responses",
>     "enabled": true,
>     "celExpression": "true",
>     "applyTo": "both",
>     "samplingRate": 100,
>     "timeout": 60,
>     "selectedGuardrailProfiles": ["dash-security:27"]
>   }'
> ```
