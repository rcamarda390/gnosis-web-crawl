---
title: "Per-User Headers: Troubleshooting"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/auth/per-user-headers.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Per-User Headers: Troubleshooting."
relates_to: ["bifrost-mcp-auth-per-user-headers", "bifrost-mcp-auth-per-user-headers-6"]
---

# Per-User Headers

> Source: https://docs.getbifrost.ai/mcp/auth/per-user-headers.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Per-User Headers: Troubleshooting.

## Troubleshooting

<AccordionGroup>
  <Accordion title="`Verification failed` on create">
    The admin sample values you supplied (`user_headers`) didn't pass upstream auth. Double-check the value spelling (some upstreams care about prefixes like `Bearer ` or hex casing), then retry.
  </Accordion>

  <Accordion title="End-users see `requires an identity` even though they sent a VK">
    The VK isn't resolving. Confirm the VK exists and the caller is sending it under one of `x-bf-vk`, `Authorization: Bearer …`, `x-api-key`, or `x-goog-api-key`. If you're behind a proxy that strips `Authorization`, switch the caller to `x-bf-vk`.
  </Accordion>

  <Accordion title="`Headers submission flow has expired`">
    Pending submission flows have a 15-minute TTL. Trigger the original action again to mint a fresh flow.
  </Accordion>

  <Accordion title="`Edit values` on the sessions page does nothing">
    Make sure Bifrost can build a public URL — if behind a proxy, set `mcp_external_client_url` so the redirect lands on the right host.
  </Accordion>
</AccordionGroup>

***

## Next Steps

* [Per-User OAuth](./per-user-oauth) — when the upstream provides OAuth
* [Headers](./headers) — when one admin key fits everyone
* [MCP Sessions](../sessions) — credential lifecycle, orphan/reactivate, revoke
* [MCP Gateway Mode](../overview#bifrost-as-an-mcp-gateway) — expose Bifrost as an MCP server for Claude Code / Cursor

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
