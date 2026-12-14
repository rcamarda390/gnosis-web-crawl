---
title: "Setting up auth: Important Notes"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/setting-up-auth.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Setting up auth: Important Notes."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up-auth.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-setting-up-auth-2.md
---

# Setting up auth

> Source: https://docs.getbifrost.ai/quickstart/gateway/setting-up-auth.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Setting up auth: Important Notes.

## Important Notes

* No Restart Required: Authentication changes take effect immediately without requiring a server restart
* Session Duration: Login sessions last for 30 days
* Password Security: Passwords are hashed and stored securely in the database
* Inference Calls: If you disable authentication on inference calls, only dashboard and admin API endpoints will be protected
* Whitelisted Routes: Routes configured in Security settings bypass auth on dashboard/admin API endpoints only. Use * at the end of a route for prefix matching (e.g., /api/webhook*)

## Disabling Authentication

To disable authentication:

1. Navigate to Workspace → Config → Security
2. Toggle off the Password protect the dashboard switch
3. Click Save Changes

After disabling, the dashboard will be accessible without authentication immediately.
