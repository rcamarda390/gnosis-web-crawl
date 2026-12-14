---
title: "Gateway Authentication: Browser app refused with 403 on /mcp"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/gateway-auth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Gateway Authentication: Browser app refused with 403 on /mcp."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-gateway-auth.md
  - by-subject/bifrost/mcp/bifrost-mcp-gateway-auth-7.md
  - by-subject/bifrost/mcp/bifrost-mcp-gateway-auth-9.md
---

# Gateway Authentication

> Source: https://docs.getbifrost.ai/mcp/gateway-auth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Gateway Authentication: Browser app refused with 403 on /mcp.

## Browser app refused with 403 on /mcp

Symptom: A browser-based MCP client on another origin gets 403 saying the origin is refused, while the same server works from a CLI or desktop client.
Cause: Browser requests to the MCP gateway must come from an allowed origin. While inference auth is off (enforce_auth_on_inference: false), only localhost origins and origins listed in allowed_origins by name or pattern are allowed; the "*" entry does not count. With inference auth on, allowed_origins applies as configured.
Fix: List the app's origin in allowed_origins (for example https://inspector.example.com or https://*.example.com). If allowed_origins already contains "*", turning on inference auth also works. Clients that send no Origin header are never affected.

## Conflicting credentials on /mcp

Symptom: conflicting credentials: an OAuth token and a virtual key header were both provided.
Cause: The client completed an OAuth flow but is also configured with a VK header, so both arrive on one request. Claude Code does this in both mode when the VK is set under x-bf-vk / X-Api-Key instead of Authorization.
Fix: Send only one credential — remove the VK header, or configure it as Authorization: Bearer <vk> so the client uses header auth and skips OAuth.

## Consent page redirects to sign-in

Symptom: Opening the consent link sends you to Bifrost's sign-in page instead of showing the identity options.
Cause: Authorizing without a Bifrost account is turned off. [mcp_enable_temp_token_auth](by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md) is off by default, so a signed-in account is the only way through.
Fix: Sign in — you'll be brought back to the consent page to choose an identity. To let people authorize without a Bifrost account, turn the toggle on.

## Session option missing, or session consent returns 401

Symptom: The consent page offers only Virtual key, or submitting Session returns 401 with session mode requires an authenticated consenting user.
Cause: Session mode grants an anonymous identity, so only a signed-in person can hand it out. The consent link's own token is not a sign-in, and neither is running with dashboard auth disabled.
Fix: Sign in to the Bifrost dashboard in the same browser and reopen the consent link, or authorize with a virtual key instead.

## Consent page says the link is no longer valid

Symptom: The consent page shows *"This link is no longer valid"*.
Cause: Consent links are one-time and short-lived. This one has expired, was already used, or was altered.
Fix: Restart the connection from your MCP client to get a fresh link.

## Client keeps re-opening the browser

Symptom: The consent flow runs on every connection.
Cause: The client isn't persisting its tokens, or its refresh token was revoked (refreshing then returns 400 invalid_grant).
Fix: Confirm the client stores its credentials; check the OAuth Grants page to see whether the grant was revoked. To see why, set the log level to debug and filter the logs on [oauth2-token]. Each sign-in, refresh, rejection and revocation is logged with its client, grant and reason. Tokens and codes are never written to the logs. A grant revoked with reason=refresh_replay means a refresh token that was already revoked was used again. The most common cause is a client that refreshed but did not save the new token, for example Codex before 0.164. A token revoked on the OAuth Grants page or with its virtual key also logs this when it is next used; the earlier family.revoked line for that grant shows the original reason.

## Token rejected after issuer change

Symptom: Previously issued tokens fail validation after changing issuer_url, and refreshing them returns 400 invalid_grant.
Cause: The iss claim in existing tokens no longer matches the configured issuer, and their grants are bound to the /mcp resource at the old address, so they cannot refresh.
Fix: Clients reconnect, authorizing again, to obtain tokens with the new issuer.
