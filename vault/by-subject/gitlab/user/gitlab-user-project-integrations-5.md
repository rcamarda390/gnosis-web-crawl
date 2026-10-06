---
title: "Project integrations: SSL verification"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Project integrations: SSL verification."
relates_to: ["gitlab-user-project-integrations", "gitlab-user-project-integrations-4"]
---

# Project integrations

> Source: https://docs.gitlab.com/user/project/integrations · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Project integrations: SSL verification.

## SSL verification

By default, the SSL certificate for outgoing HTTP requests is verified based on
an internal list of certificate authorities. The SSL certificate cannot
be self-signed.

You can disable SSL verification when you configure
[webhooks](webhooks.md#configure-webhooks) and some integrations.

## Related topics

- [Integrations API](../../../api/project_integrations.md)
- [GitLab Developer Portal](https://developer.gitlab.com)
