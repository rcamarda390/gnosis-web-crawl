---
title: "Authentication: TLS and certificates"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/authentication.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Authentication: TLS and certificates."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-authentication.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-authentication-4.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-authentication-6.md
---

# Authentication

> Source: https://docs.getbifrost.ai/features/agent-gateway/authentication.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Authentication: TLS and certificates.

## TLS and certificates

Expand TLS and certificates for card authentication or request authentication. Each connection has its own settings.

Expanded request TLS settings with certificate verification, CA certificate, and mTLS client certificate and key fields

| Setting | Use it when |
| - | - |
| CA certificate, PEM | The upstream uses a private certificate authority that Bifrost does not already trust. |
| mTLS client certificate and key | The upstream requires a client certificate. Supply both PEM values. |
| Skip TLS verification | You deliberately need to bypass server certificate verification in an isolated test environment. |

TLS settings here configure Bifrost's upstream connections. They do not configure the certificate clients use to connect to Bifrost.

> [accordion] OAuth requirements and discovery
>
> Agent authentication supports the shared OAuth client-credentials grant. Interactive sign-in and per-user OAuth consent are not part of agent registration.
>
> Bifrost sends the client ID and secret in the token request form, then uses the returned access token as a Bearer credential. Your authorization server must accept this client-authentication method. Configure scopes and resource when your authorization server requires them.
>
> Provide token_url directly, or use discovery_url. With only provider_url, Bifrost reads /.well-known/oauth-authorization-server at that URL. A discovered token endpoint must have the same origin as its discovery document. If your authorization server publishes a token endpoint on another origin, set token_url explicitly.
>
> The connection's TLS settings also apply to OAuth discovery and token requests. Card authentication and request authentication remain separate, even when they use the same OAuth client.

## TLS and certificates (cont. 1)

> [accordion] Configure authentication through config.json or Helm
>
> This example uses different credentials for card discovery and runtime requests. Replace the URLs with your agent's endpoints and provide the referenced environment variables.
>
> > [tab] config.json
> >
> > ```json theme={null}
> > {
> >   "agents": [
> >     {
> >       "name": "library-research",
> >       "agent_card_url": "https://research.example.com/.well-known/agent-card.json",
> >       "discovery_auth": {
> >         "type": "headers",
> >         "headers": {
> >           "Authorization": "env.AGENT_CARD_AUTHORIZATION"
> >         }
> >       },
> >       "runtime_auth": {
> >         "type": "headers",
> >         "advanced": true,
> >         "headers": {
> >           "X-Agent-Key": "env.AGENT_RUNTIME_KEY"
> >         },
> >         "tls": {
> >           "ca_cert_pem": "env.AGENT_CA_CERT_PEM"
> >         }
> >       },
> >       "forward_accepted_credential": true,
> >       "forward_accepted_credential_overrides_auth": false
> >     }
> >   ]
> > }
> > ```
>
> > [tab] Helm values
> >
> > ```yaml theme={null}
> > bifrost:
> >   agents:
> >     - name: library-research
> >       agent_card_url: https://research.example.com/.well-known/agent-card.json
> >       discovery_auth:
> >         type: headers
> >         headers:
> >           Authorization: env.AGENT_CARD_AUTHORIZATION
> >       runtime_auth:
> >         type: headers
> >         advanced: true
> >         headers:
> >           X-Agent-Key: env.AGENT_RUNTIME_KEY
> >         tls:
> >           ca_cert_pem: env.AGENT_CA_CERT_PEM
> >       forward_accepted_credential: true
> >       forward_accepted_credential_overrides_auth: false
> > ```
>

## TLS and certificates (cont. 2)

> advanced records the manual configuration choice. security_schemes, when supplied, names the card requirements your configuration satisfies. forward_accepted_credential_overrides_auth: true selects the incoming credential on a header collision. Use runtime_auth: { "type": "none", "advanced": true } when the forwarded credential is the only runtime authentication.
>
> Agent registrations are reconciled at startup. Keep the complete registration, including access grants, in the declaration you manage. See [configuration](by-subject/bifrost/features/bifrost-features-agent-gateway-configuration.md) for source-of-truth behavior.
