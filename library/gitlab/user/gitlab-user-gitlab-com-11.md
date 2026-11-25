---
title: "GitLab.com settings: SSH host keys fingerprints"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab.com settings: SSH host keys fingerprints."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-com.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-10.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-12.md
---

# GitLab.com settings

> Source: https://docs.gitlab.com/user/gitlab_com · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab.com settings: SSH host keys fingerprints.

## SSH host keys fingerprints

Go to the current instance configuration to see the SSH host key fingerprints on
GitLab.com.

1. Sign in to GitLab.
1. In the left sidebar, select Help > Help.
1. On the Help page, select Check the current instance configuration.

In the instance configuration, you see the SSH host key fingerprints:

| Algorithm        | MD5 (deprecated) | SHA256  |
|------------------|------------------|---------|
| ECDSA            | f1:d0:fb:46:73:7a:70:92:5a:ab:5d:ef:43:e2:1c:35 | SHA256:HbW3g8zUjNSksFbqTiUWPWg2Bq1x8xdGUrliXFzSnUw |
| ED25519          | 2e:65:6a:c8:cf:bf:b2:8b:9a:bd:6d:9f:11:5c:12:16 | SHA256:eUXGGm1YGsMAS7vkcx6JOJdOGHPem5gQp4taiCfCLB8 |
| RSA              | b6:03:0e:39:97:9e:d0:e7:24:ce:a3:77:3e:01:42:09 | SHA256:ROQFvPThGrW4RuWLoL9tq9I9zJ42fK4XywyRtbOz/EQ |

The first time you connect to a GitLab.com repository, one of these keys is
displayed in the output.

## SSH key restrictions

GitLab.com uses the default [SSH key restrictions](https://docs.gitlab.com/security/ssh_keys_restrictions.md).

## SSH known_hosts entries

To skip manual fingerprint confirmation in SSH, add the following to .ssh/known_hosts:

```plaintext
gitlab.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIAfuCHKVTjquxvt6CM6tdG4SLp1Btn/nOeHHE5UOzRdf
gitlab.com ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQCsj2bNKTBSpIYDEGk9KxsGh3mySTRgMtXL583qmBpzeQ+jqCMRgBqB98u3z++J1sKlXHWfM9dyhSevkMwSbhoR8XIq/U0tCNyokEi/ueaBMCvbcTHhO7FcwzY92WK4Yt0aGROY5qX2UKSeOvuP4D6TPqKF1onrSzH9bx9XUf2lEdWT/ia1NEKjunUqu1xOB/StKDHMoX4/OKyIzuS0q/T1zOATthvasJFoPrAjkohTyaDUz2LN5JoH839hViyEG82yB+MjcFV5MU3N1l1QL3cVUCh93xSaua1N85qivl+siMkPGbO5xR/En4iEY6K2XPASUEMaieWVNTRCtJ4S8H+9
gitlab.com ecdsa-sha2-nistp256 AAAAE2VjZHNhLXNoYTItbmlzdHAyNTYAAAAIbmlzdHAyNTYAAABBBFSMqzJeV9rUzU4kWitGjeR4PWSa29SPqJ1fVkhtj3Hw9xjLVXVYrU9QlYWrOLXBpQ6KWjbjTDTdDkoohFzgbEY=
```

## Visibility settings

Projects, groups, and snippets have the
[Internal visibility](by-subject/gitlab/user/gitlab-user-public-access.md)
setting [disabled on GitLab.com](https://gitlab.com/gitlab-org/gitlab/-/issues/12388).

## Webhooks

The following limits apply for [webhooks](by-subject/gitlab/user/gitlab-user-project-integrations-webhooks.md).

## Rate limits

The number of times each minute that webhooks in a top-level namespace can be called.
All project and group webhooks in the namespace share this limit.
The limit varies depending on your plan and the number of seats in your subscription.

| Plan                                                   | Default for GitLab.com |
|--------------------------------------------------------|------------------------|
| GitLab Free                                            | 500                  |
| GitLab Premium, 99 seats or fewer                    | 1,600                |
| GitLab Premium, 100-399 seats                        | 2,800                |
| GitLab Premium, 400 seats or more                    | 4,000                |
| GitLab Ultimate and open source, 999 seats or fewer  | 6,000                |
| GitLab Ultimate and open source, 1,000-4,999 seats   | 9,000                |
| GitLab Ultimate and open source, 5,000 seats or more | 13,000               |

When the rate limit is reached, all webhooks in the namespace are temporarily disabled and
automatically re-enabled in the next minute.

When rate limited, a badge appears next to the webhook in the webhook list. On the webhook edit
page, a message states how many times per minute the namespace limit was exceeded and when webhooks
are re-enabled.

System hooks managed by [organization](by-subject/gitlab/user/gitlab-user-organization.md) administrators can be called
500 times each minute for each organization. All system hooks in the organization share this limit.
When the limit is reached, the organization's system hooks are temporarily disabled and
automatically re-enabled in the next minute.
