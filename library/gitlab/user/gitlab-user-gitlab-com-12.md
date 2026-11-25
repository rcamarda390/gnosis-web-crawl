---
title: "GitLab.com settings: Security policy limits"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab.com settings: Security policy limits."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-com.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-11.md
---

# GitLab.com settings

> Source: https://docs.gitlab.com/user/gitlab_com · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab.com settings: Security policy limits.

## Security policy limits

The maximum number of policies that you can add to a security policy project. These limits apply to each policy type individually. For example, you can have five merge request approval policies and five scan execution policies in the same security policy project.

| Policy type                                            | Default limit                             |
|--------------------------------------------------------|-------------------------------------------|
| Merge request approval policies                        | Five policies per security policy project |
| Scan execution policies                                | Five policies per security policy project |
| Pipeline execution policies                            | Five policies per security policy project |
| Vulnerability management policies                      | Five policies per security policy project |

## Other limits

| Setting                                                             | Default for GitLab.com |
|:--------------------------------------------------------------------|:-----------------------|
| Number of webhooks                                                  | 100 for each project, 50 for each group (subgroup webhooks are not counted towards parent group limits) |
| Maximum payload size                                                | 25 MB                  |
| Timeout                                                             | 10 seconds             |
| [Parallel Pages deployments](https://docs.gitlab.com/project/pages/parallel_deployments.md#limits) | 100 extra deployments (Premium tier), 500 extra deployments (Ultimate tier) |

For GitLab Self-Managed instance limits, see:

- [Webhook rate limit](https://docs.gitlab.com/administration/instance_limits.md#webhook-rate-limit).
- [Number of webhooks](https://docs.gitlab.com/administration/instance_limits.md#number-of-webhooks).
- [Webhook timeout](https://docs.gitlab.com/administration/instance_limits.md#webhook-timeout).
- [Parallel Pages deployments](https://docs.gitlab.com/administration/instance_limits.md#number-of-parallel-pages-deployments).
