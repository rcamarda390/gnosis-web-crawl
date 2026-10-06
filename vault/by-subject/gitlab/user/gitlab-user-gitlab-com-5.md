---
title: "GitLab.com settings: CI/CD (cont. 5)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab.com settings: CI/CD (cont. 5)."
relates_to: ["gitlab-user-gitlab-com", "gitlab-user-gitlab-com-4", "gitlab-user-gitlab-com-6"]
---

# GitLab.com settings

> Source: https://docs.gitlab.com/user/gitlab_com · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab.com settings: CI/CD (cont. 5).

## CI/CD (cont. 5)

| Setting                                                                          | GitLab.com                                                                                                 | Default (GitLab Self-Managed) |
|----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|-------------------------------|
| Maximum manual job run rate per project (for a given user)                       | `200` each minute                                                                                          | See [Job retry and manual job run rate limits](../../administration/cicd/limits.md#job-retry-and-manual-job-run-rate-limits). |
| Maximum pipeline deletion rate per pipeline (for a given user) | `5` each minute   | See [Pipeline deletion rate limits](../../administration/cicd/limits.md#pipeline-deletion-rate-limits). |
| Maximum pipeline deletion rate per project (for a given user)  | `400` each minute | See [Pipeline deletion rate limits](../../administration/cicd/limits.md#pipeline-deletion-rate-limits). |
| Maximum number of downstream pipelines in a pipeline's hierarchy tree            | `1000`                                                                                                     | See [Limit pipeline hierarchy size](../../administration/cicd/limits.md#limit-pipeline-hierarchy-size). |
| Maximum number of pipeline creation requests per project, commit, and user (per minute) | `25`                                                                                                | See [pipeline creation rate limits](../../administration/cicd/limits.md#pipeline-creation-rate-limits). |

## Container registry

| Setting                                | GitLab.com                       | GitLab Self-Managed |
|:---------------------------------------|:---------------------------------|------------------------|
| Domain name                            | `registry.gitlab.com`            |                        |
| IP address                             | `35.227.35.254`                  |                        |
| CDN domain name                        | `cdn.registry.gitlab-static.net` |                        |
| CDN IP address                         | `34.149.22.116`                  |                        |
| Authorization token duration (minutes) | `15`                             | See [increase container registry token duration](../../administration/packages/container_registry.md#increase-token-duration). |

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

[Diff limits can be changed](../../administration/diff_limits.md#configure-diff-limits)
in GitLab Self-Managed.
