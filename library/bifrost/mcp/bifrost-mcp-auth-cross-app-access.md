---
title: "Cross App Access (ID-JAG)"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/cross-app-access.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Cross App Access (ID-JAG)."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-cross-app-access-2.md
---

# Cross App Access (ID-JAG)

> Source: https://docs.getbifrost.ai/mcp/auth/cross-app-access.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Cross App Access (ID-JAG).

> Reach SaaS MCP servers such as Linear or Notion as each user, through Okta Cross App Access, with no per-user consent and no shared admin credential.

## Overview

Cross App Access (XAA) lets an administrator approve "Bifrost may reach Linear for our users" once, in Okta. After that, every assigned user's agent can call the upstream MCP server as that user, with the user's own permissions there, without connecting anything.

It is the id_jag profile of the [Token Exchange](by-subject/bifrost/mcp/bifrost-mcp-auth-token-exchange.md) auth type. For each user, Bifrost:

1. Exchanges the user's Okta ID token or refresh token, captured when they signed in to Bifrost, for an ID-JAG: an identity assertion addressed to the upstream server's authorization server. Okta applies its Cross App Access policy here.
2. Presents the ID-JAG to the upstream authorization server with the jwt-bearer grant, authenticated as Bifrost's own client at that server, and receives the user's access token.

The upstream token is cached in memory per user until shortly before it expires, and so is the ID-JAG: when the upstream token lapses, Bifrost re-presents the same ID-JAG while it is still valid instead of asking Okta for a new one. For users, neither is written to the database. The one exception is the admin's verification credential: the admin's own upstream token, and their Okta refresh token when there is one, stored so Bifrost can discover the server's tools. See Token lifetime and revocation.

| | Direct token exchange | Cross App Access (id_jag) |
| - | - | - |
| Who issues the upstream token | Your identity provider | The upstream service's own authorization server |
| Works with | Internal servers that trust your identity provider | Services that accept ID-JAGs (for example the Okta Cross App Access launch partners) |
| Subject sent to the identity provider | The caller's access token | The user's ID token or refresh token from their Bifrost SSO sign-in |

## Overview (cont. 1)

> [!NOTE]
>
> Bifrost Enterprise only, with Okta as the SSO provider: Okta is the identity provider that issues ID-JAGs today. This page covers Bifrost reaching upstream servers. The other direction, AI apps such as Claude reaching Bifrost through Okta, is set up under User Provisioning → Cross App Access.

## Prerequisites

* Users sign in to Bifrost through Okta. The subject of the exchange is the token Okta issued to Bifrost's SSO application, taken from the user's most recently refreshed SSO session. This works however the request identifies the user, including an identity-provider bearer token or a Bifrost-issued MCP token in user mode. A user with no SSO session gets an error asking them to sign in. Requests that identify no user, such as a plain virtual key, cannot use this profile. The upstream token is cached per user until shortly before it expires.
* Bifrost's SSO application is registered as an AI agent in Okta. In Okta, go to Directory → AI agents → Register AI agent, and select the existing OIDC application Bifrost uses for SSO. Enable the Token Exchange grant on that application. Okta accepts a subject token only from the application it was issued to, so Bifrost always requests the ID-JAG as this application; there is no separate exchange application to configure. If the agent's status shows as Staged, choose Actions → Activate before adding a resource connection.
* A resource connection from Bifrost to the service. On the AI agent, add a resource connection to the service's app in Okta, with the scopes Bifrost may request. Enter the client ID Bifrost has at the service.
* A client for Bifrost at the service's authorization server. The service must let you register Bifrost as an OAuth client that may use the jwt-bearer grant. How this is done varies by service, and not every service offers it yet.
