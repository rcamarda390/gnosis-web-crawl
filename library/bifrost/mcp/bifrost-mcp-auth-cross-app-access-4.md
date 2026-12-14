---
title: "Cross App Access (ID-JAG): Troubleshooting"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/cross-app-access.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Cross App Access (ID-JAG): Troubleshooting."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-auth-cross-app-access.md
  - by-subject/bifrost/mcp/bifrost-mcp-auth-cross-app-access-3.md
---

# Cross App Access (ID-JAG)

> Source: https://docs.getbifrost.ai/mcp/auth/cross-app-access.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Cross App Access (ID-JAG): Troubleshooting.

## Troubleshooting

### "Sign in to Bifrost with your identity provider"

The user has no SSO session Bifrost can use as the subject. Have them sign in to the Bifrost dashboard through Okta once.

### The identity provider declined to issue a token

Okta refused the ID-JAG. Check that the user is assigned to the service's app, that the AI agent has a resource connection to it, that the Token Exchange grant is enabled, and that audience matches the resource connection.

### Upstream authorization server refused the ID-JAG

The error names the server's reason. Common causes are a client ID mismatch between Okta's resource connection and resource_client_id, or a user with no linked account at the service.

### "does not support the jwt-bearer grant"

The authorization server at the audience does not advertise urn:ietf:params:oauth:grant-type:jwt-bearer, so it cannot redeem an ID-JAG. If you know it does, set resource_token_endpoint explicitly.

### "names issuer ..., not the audience"

The metadata Bifrost fetched for the audience names a different issuer, so Bifrost sends nothing there. Check that audience matches the issuer in Okta's resource connection exactly. If the service really redeems ID-JAGs addressed to that audience at another server, set resource_token_endpoint to its token endpoint.
