---
title: "Authentication: Additional agent endpoints (cont. 2)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/authentication.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Authentication: Additional agent endpoints (cont. 2)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-authentication.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-authentication-2.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-authentication-4.md
---

# Authentication

> Source: https://docs.getbifrost.ai/features/agent-gateway/authentication.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Authentication: Additional agent endpoints (cont. 2).

## Additional agent endpoints (cont. 2)

> [tab] API
>
> Include credential_origins in an authenticated POST /api/agents or PUT /api/agents/{name} request. Updates replace the registration, so include the authentication and access settings you intend to keep.
>
> ```json theme={null}
> {
>   "name": "library-research",
>   "agent_card_url": "https://cards.example.com/.well-known/agent-card.json",
>   "enabled": true,
>   "credential_origins": ["https://research.internal:9000"],
>   "runtime_auth": {
>     "type": "headers",
>     "advanced": true,
>     "headers": {
>       "Authorization": "env.RESEARCH_AGENT_AUTHORIZATION"
>     }
>   }
> }
> ```
>
> See the [registration API reference](https://docs.getbifrost.ai/api-reference/agent-gateway/register-agent.md) for the complete request.

> [tab] config.json
>
> ```json theme={null}
> {
>   "client": {
>     "a2a_private_allowlist": ["research.internal"]
>   },
>   "agents": [
>     {
>       "name": "library-research",
>       "agent_card_url": "https://cards.example.com/.well-known/agent-card.json",
>       "credential_origins": ["https://research.internal:9000"],
>       "runtime_auth": {
>         "type": "headers",
>         "advanced": true,
>         "headers": {
>           "Authorization": "env.RESEARCH_AGENT_AUTHORIZATION"
>         }
>       }
>     }
>   ]
> }
> ```

> [tab] Helm
>
> ```yaml theme={null}
> bifrost:
>   client:
>     a2aPrivateAllowlist:
>       - research.internal
>   agents:
>     - name: library-research
>       agent_card_url: https://cards.example.com/.well-known/agent-card.json
>       credential_origins:
>         - https://research.internal:9000
>       runtime_auth:
>         type: headers
>         advanced: true
>         headers:
>           Authorization: env.RESEARCH_AGENT_AUTHORIZATION
> ```

## Additional agent endpoints (cont. 3)

| Field | Type | Required | Description |
| - | - | - | - |
| agents[].credential_origins | array of strings | No | Up to 32 additional HTTP or HTTPS origins permitted for this agent's runtime requests and credentials. Empty by default; the card origin is always permitted. |

OAuth discovery and token requests follow the network allowlist. The credential-origin list controls runtime destinations. A discovered token endpoint must still share the discovery document's origin. Configure token_url explicitly when your authorization server uses a separate token origin.

## Override the card

Turn on Configure manually when the card's requirements are incorrect, cannot be represented by the automatic selection, or differ from the authentication you want Bifrost to send. You can then choose the type and headers yourself.

For example, if the card requires an Authorization header but your server accepts X-Agent-Key, enable Configure manually, select Headers, and configure X-Agent-Key with the value your server expects.

Manual authentication enabled with a custom X-Agent-Key header

This option applies to request authentication. Card authentication is always configured independently because Bifrost has not read the card yet.

> [!WARNING]
>
> Selecting No authentication means Bifrost sends no configured runtime credential. Use it when your agent accepts unauthenticated requests or authenticates with the caller's forwarded credential.
