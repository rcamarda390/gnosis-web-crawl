---
title: "GitLab.com settings: Container registry"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab.com settings: Container registry."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-com.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-6.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-8.md
---

# GitLab.com settings

> Source: https://docs.gitlab.com/user/gitlab_com · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab.com settings: Container registry.

## Container registry

| Setting                                | GitLab.com                       | GitLab Self-Managed |
|:---------------------------------------|:---------------------------------|------------------------|
| Domain name                            | registry.gitlab.com            |                        |
| IP address                             | 35.227.35.254                  |                        |
| CDN domain name                        | cdn.registry.gitlab-static.net |                        |
| CDN IP address                         | 34.149.22.116                  |                        |
| Authorization token duration (minutes) | 15                             | See [increase container registry token duration](https://docs.gitlab.com/administration/packages/container_registry.md#increase-token-duration). |

To use the GitLab container registry, Docker clients must have access to:

- The registry endpoint and GitLab.com for authorization.
- Google Cloud Storage (see [IP ranges that Google makes available to users on the internet](https://knowledge.workspace.google.com/admin/security/obtain-google-ip-address-ranges)) or Google Cloud Content Delivery Network to download images.

GitLab.com is fronted by Cloudflare.
For incoming connections to GitLab.com, you must allow CIDR blocks of Cloudflare
([IPv4](https://www.cloudflare.com/ips-v4/) and [IPv6](https://www.cloudflare.com/ips-v6/)).

## Diff display limits

The settings for the display of diff files cannot be changed on GitLab.com. These limits
apply to both the GitLab UI and API endpoints.

| Setting                 | Definition                                     | GitLab.com |
|-------------------------|------------------------------------------------|------------|
| Maximum diff patch size | The total size of the entire diff.             | 200 KB |
| Maximum diff files      | The total number of files changed in a diff.   | 3,000 |
| Maximum diff lines      | The total number of lines changed in a diff.   | 100,000 |

[Diff limits can be changed](https://docs.gitlab.com/administration/diff_limits.md#configure-diff-limits)
in GitLab Self-Managed.

## Email

Email configuration settings, IP addresses, and aliases.

### Confirmation settings

GitLab.com uses these email confirmation settings:

- [email_confirmation_setting](https://docs.gitlab.com/administration/settings/sign_up_restrictions.md#confirm-user-email)
  is set to Hard.
- [unconfirmed_users_delete_after_days](https://docs.gitlab.com/administration/moderate_users.md#automatically-delete-unconfirmed-users)
  is set to three days.

### IP addresses

GitLab.com uses [Mailgun](https://www.mailgun.com/) to send emails from the mg.gitlab.com domain,
and has its own dedicated IP addresses:

- 23.253.183.236
- 69.72.35.190
- 69.72.44.107
- 159.135.226.146
- 161.38.202.219
- 192.237.158.143
- 192.237.159.239
- 198.61.254.136
- 198.61.254.160
- 209.61.151.122

The IP addresses for mg.gitlab.com are subject to change at any time.

### Service Desk alias

GitLab.com has a mailbox configured for Service Desk with the email address:
contact-project+%{key}@incoming.gitlab.com. To use this mailbox, configure the
[custom suffix](https://docs.gitlab.com/project/service_desk/configure.md#configure-a-suffix-for-service-desk-alias-email) in project
settings.

## Gitaly RPC concurrency limits on GitLab.com

Per-repository Gitaly RPC concurrency and queuing limits are configured for different types of Git
operations, like git clone. When these limits are exceeded, a
fatal: remote error: GitLab is currently unable to handle this request due to load message is
returned to the client.

A fetch or clone operation is concurrent when the operation starts before a previous operation finishes.

| Operation               | GitLab.com limit         |
|:------------------------|:-------------------------|
| HTTP fetches and clones | 60 concurrent operations |
| SSH fetches and clones  | 30 concurrent operations |

For administrator documentation, see
[limit RPC concurrency](https://docs.gitlab.com/administration/gitaly/concurrency_limiting.md#limit-rpc-concurrency).
