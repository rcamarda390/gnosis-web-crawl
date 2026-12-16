---
title: "Remote team server: Options"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/recipes/remote-team-server.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Remote team server: Options."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-recipes-remote-team-server.md
---

# Remote team server

> Source: https://www.agent-memory.dev/docs/recipes/remote-team-server.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Remote team server: Options.

## Options

* Per-person scope. Set TEAM_MODE=shared, TEAM_ID, and USER_ID to scope memories to a team and a user, and to use the team feed. See [Sharing](by-subject/agentmemory-site/docs/agentmemory-site-docs-sharing.md).
* Many writers. A server with several concurrent writers can use Redis for state. See [Storage backend](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md).
* Browser access from another origin. List the origin in VIEWER_ALLOWED_ORIGINS. Otherwise writes with that Origin header get a 403.

Read [Security](by-subject/agentmemory-site/docs/agentmemory-site-docs-security.md) before you put the server on a network.
