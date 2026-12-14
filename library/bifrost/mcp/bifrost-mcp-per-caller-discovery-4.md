---
title: "Per-Caller Discovery: Keeping discoveries current"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/per-caller-discovery.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Per-Caller Discovery: Keeping discoveries current."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery.md
  - by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery-3.md
  - by-subject/bifrost/mcp/bifrost-mcp-per-caller-discovery-5.md
---

# Per-Caller Discovery

> Source: https://docs.getbifrost.ai/mcp/per-caller-discovery.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Per-Caller Discovery: Keeping discoveries current.

## Keeping discoveries current

There is no periodic sync: a caller's discovery stays as it was made until it is replaced or deleted. When the upstream server adds or removes tools, a caller's discovery is made again when:

* Their session is refreshed: Refresh tools on the [MCP Sessions](by-subject/bifrost/mcp/bifrost-mcp-sessions.md) page, or POST /api/mcp/sessions/{id}/refresh. It uses the credential the session stores, so the caller does not sign in again.
* They sign in again: re-authenticating an OAuth session, or editing a header session's values, discovers again as any sign-in does.
* Their discovery was deleted: they are offered the connect tool, and their next connect discovers again (see below).

Token Exchange callers have no session rows, so their discovery is made again only after it is deleted.

POST /api/mcp/client/{id}/refresh-tools does not apply: the server keeps no tool list of its own, and the call returns 400.

## When a discovery is deleted

A caller's discovery is deleted in the same write as the stored credential it was made with, so an OAuth or header caller never keeps tools they can no longer call. It is deleted when:

* the caller's session is revoked on the [MCP Sessions](by-subject/bifrost/mcp/bifrost-mcp-sessions.md) page;
* their OAuth token is rejected on refresh, or is found expired with no way to refresh it, and the session needs re-authentication;
* the server's oauth_config is rotated, which sends every OAuth session to needs_reauth;
* the server's required header names change, which sends every header session to needs_update;
* the server's token exchange settings change;
* a Token Exchange caller's tool call can't get a token, because the identity provider declines the exchange or the caller has no valid identity token or sign-in;
* an orphaned credential is cleaned up after the retention period;
* the caller's virtual key is deleted;
* the server is deleted, or Per-Caller Discovery is turned off.

Token Exchange stores no per-caller credential, so a caller whose identity token is revoked or expires keeps their discovery until one of these happens, usually at their next tool call.

Afterwards, the caller is offered the connect tool again while the server still offers one. A deleted server, or one with Per-Caller Discovery turned off, offers none.

## Turning it on or off

Changing the setting changes what the server keeps, so saving deletes something either way. The UI shows a warning under the toggle before you save.

* Turning it on deletes the server's admin credential and the discovery made with it. Callers' own credentials are kept, and each caller's tools are discovered with them when they next connect or sign in. A verified server stays verified.
* Turning it off deletes every caller's discovery. The server goes back to pending_verification until an admin completes its admin step again, which discovers with the admin's credential and keeps it:
  * Per-User OAuth: the server keeps its OAuth registration, so callers keep their sign-ins. Verify it from its view sheet, or with POST /api/mcp/client/{id}/initiate-verification or /reauthorize, which sign the admin in on that registration.
  * Per-User Headers: verify it with sample values (POST /api/mcp/client/{id}/verify-headers).
  * Token Exchange: verify it as yourself (POST /api/mcp/client/{id}/verify-exchange).
