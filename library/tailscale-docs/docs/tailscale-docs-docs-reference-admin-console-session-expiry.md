---
title: "Do admin console sessions expire?"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/admin-console-session-expiry.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Do admin console sessions expire?."
relates_to:
---

# Do admin console sessions expire?

> Source: https://tailscale.com/docs/reference/admin-console-session-expiry.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Do admin console sessions expire?.

Last validated Sep 30, 2025

Yes.

A browser session that is accessing the Tailscale [admin console](https://console.tailscale.com/admin) has an expiry of 30 days. This expiry is unrelated to any key expiry. If your browser session is open to the admin console for more than 30 days, you will need to refresh your browser session or open a new browser session to continue engaging with the admin console.

You cannot configure the 30-day expiry for an admin console session. However, you can [configure the session to timeout][docs-session-timeout] after a period of inactivity.

[docs-session-timeout]: /docs/account/admin-console-session-timeout
