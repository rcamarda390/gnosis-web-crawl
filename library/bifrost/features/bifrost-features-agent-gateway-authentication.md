---
title: "Authentication"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/authentication.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Authentication."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-authentication-2.md
---

# Authentication

> Source: https://docs.getbifrost.ai/features/agent-gateway/authentication.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Authentication.

> Fetch a protected Agent Card, authenticate agent requests, and preserve caller attribution for LLM and MCP calls.

A request can cross several authentication boundaries. Configure each one for the service receiving it.

| Who is connecting? | What authenticates the call? | Where do you set it? |
| - | - | - |
| Your application calls an agent through Bifrost | Your application's Bifrost virtual key or supported enterprise identity | Send it with the request from your application. |
| Bifrost fetches the agent card | Credentials required by the server hosting the card, if it is protected | Card fetch options in the registration form. |
| Bifrost sends work to your agent | Credentials required by your agent's API | Request authentication in the registration form. |
| Your agent calls Bifrost for models or tools | A Bifrost credential sent by your agent, such as the caller's forwarded virtual key | Configure your agent server to send it on its LLM and MCP requests. |

The Agent Card is an A2A discovery document. It describes what an agent can do, where to call it, and which authentication its requests require. Bifrost needs to fetch that document before it can read those requirements.

## Fetch a protected card

In Agent Gateway, add or edit an agent. Expand the card options next to the Agent Card URL and configure authentication before fetching the card.

Expanded Card fetch options with an example Authorization header for a protected agent card

Choose No authentication for a public card, Headers for a token or custom header, or OAuth 2.0 client credentials when Bifrost must obtain an access token.

Using env. or vault. references for card credentials, request credentials, or TLS settings requires dashboard authentication when inspecting, creating, or editing an agent. Preserving stored secrets through masked placeholders on an update also requires dashboard authentication. Operator declarations in config.json can use secret references even when dashboard authentication is disabled.

> [!NOTE]
>
> Card authentication only authenticates the card fetch. Configure request authentication separately, even if both connections use the same credential.

## Authenticate agent requests

After you fetch the card, Request authentication selects the authentication type and required fields advertised by the agent. Enter the credentials your agent expects in those fields. For example, a card advertising bearer authentication adds an Authorization field where you enter Bearer YOUR_AGENT_TOKEN.

Request authentication selected from the agent card, with an example Authorization value

If the card offers alternatives, select a Card requirement. Names joined with + are requirements that must be satisfied together.

Card requirement selector offering agentBearer or the combined agentBearer + workspaceKey requirement

| Type | What to supply |
| - | - |
| Headers | The required header values, such as Authorization: Bearer … or X-Agent-Key |
| OAuth 2.0 client credentials | Client ID, client secret, token endpoint or discovery information, and any required scopes or resource |
| No authentication | No runtime credential. Custom TLS can still be configured. |
