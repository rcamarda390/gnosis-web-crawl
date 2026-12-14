---
title: "Enterprise setup: Session lifetime"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/cli/enterprise-setup.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Enterprise setup: Session lifetime."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-cli-enterprise-setup.md
---

# Enterprise setup

> Source: https://docs.getbifrost.ai/quickstart/cli/enterprise-setup.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Enterprise setup: Session lifetime.

## Session lifetime

An SSO access token is valid for one hour and refreshes automatically with a refresh token that is valid for 30 days and rotates on each use. If the refresh token expires or is revoked, commands fail with exit code 3; run bifrost auth login again. bifrost auth logout revokes the session and removes the stored SSO and dashboard session credentials from the context.

## Next steps

> [card] [Coding agents](by-subject/bifrost/quickstart/bifrost-quickstart-cli-coding-agents.md)
>
> Launch Claude Code, Codex, OpenCode, or Gemini through Bifrost.

> [card] [Contexts and credentials](by-subject/bifrost/quickstart/bifrost-quickstart-cli-contexts.md)
>
> Work across environments and configure CI.

> [card] [Commands](by-subject/bifrost/quickstart/bifrost-quickstart-cli-commands.md)
>
> Inspect, query, and administer the gateway.

> [card] [User Provisioning](by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md)
>
> Connect your identity provider for Enterprise SSO.
