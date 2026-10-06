---
title: "GitLab.com settings: SSH `known_hosts` entries"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab.com settings: SSH `known_hosts` entries."
relates_to: ["gitlab-user-gitlab-com", "gitlab-user-gitlab-com-9", "gitlab-user-gitlab-com-11"]
---

# GitLab.com settings

> Source: https://docs.gitlab.com/user/gitlab_com · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab.com settings: SSH `known_hosts` entries.

## SSH `known_hosts` entries

To skip manual fingerprint confirmation in SSH, add the following to `.ssh/known_hosts`:

```plaintext
gitlab.com ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIAfuCHKVTjquxvt6CM6tdG4SLp1Btn/nOeHHE5UOzRdf
gitlab.com ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAABAQCsj2bNKTBSpIYDEGk9KxsGh3mySTRgMtXL583qmBpzeQ+jqCMRgBqB98u3z++J1sKlXHWfM9dyhSevkMwSbhoR8XIq/U0tCNyokEi/ueaBMCvbcTHhO7FcwzY92WK4Yt0aGROY5qX2UKSeOvuP4D6TPqKF1onrSzH9bx9XUf2lEdWT/ia1NEKjunUqu1xOB/StKDHMoX4/OKyIzuS0q/T1zOATthvasJFoPrAjkohTyaDUz2LN5JoH839hViyEG82yB+MjcFV5MU3N1l1QL3cVUCh93xSaua1N85qivl+siMkPGbO5xR/En4iEY6K2XPASUEMaieWVNTRCtJ4S8H+9
gitlab.com ecdsa-sha2-nistp256 AAAAE2VjZHNhLXNoYTItbmlzdHAyNTYAAAAIbmlzdHAyNTYAAABBBFSMqzJeV9rUzU4kWitGjeR4PWSa29SPqJ1fVkhtj3Hw9xjLVXVYrU9QlYWrOLXBpQ6KWjbjTDTdDkoohFzgbEY=
```

## Visibility settings

Projects, groups, and snippets have the
[Internal visibility](../public_access.md#internal-projects-and-groups)
setting [disabled on GitLab.com](https://gitlab.com/gitlab-org/gitlab/-/issues/12388).

## Webhooks

The following limits apply for [webhooks](../project/integrations/webhooks.md).

## Rate limits

The number of times each minute that webhooks in a top-level namespace can be called.
All project and group webhooks in the namespace share this limit.
The limit varies depending on your plan and the number of seats in your subscription.

| Plan                                                   | Default for GitLab.com |
|--------------------------------------------------------|------------------------|
| GitLab Free                                            | `500`                  |
| GitLab Premium, `99` seats or fewer                    | `1,600`                |
| GitLab Premium, `100-399` seats                        | `2,800`                |
| GitLab Premium, `400` seats or more                    | `4,000`                |
| GitLab Ultimate and open source, `999` seats or fewer  | `6,000`                |
| GitLab Ultimate and open source, `1,000-4,999` seats   | `9,000`                |
| GitLab Ultimate and open source, `5,000` seats or more | `13,000`               |

When the rate limit is reached, all webhooks in the namespace are temporarily disabled and
automatically re-enabled in the next minute.

When rate limited, a badge appears next to the webhook in the webhook list. On the webhook edit
page, a message states how many times per minute the namespace limit was exceeded and when webhooks
are re-enabled.

## Security policy limits

The maximum number of policies that you can add to a security policy project. These limits apply to each policy type individually. For example, you can have five merge request approval policies and five scan execution policies in the same security policy project.

| Policy type                                            | Default limit                             |
|--------------------------------------------------------|-------------------------------------------|
| Merge request approval policies                        | Five policies per security policy project |
| Scan execution policies                                | Five policies per security policy project |
| Pipeline execution policies                            | Five policies per security policy project |
| Vulnerability management policies                      | Five policies per security policy project |
