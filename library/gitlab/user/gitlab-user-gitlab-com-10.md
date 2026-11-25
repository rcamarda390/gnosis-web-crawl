---
title: "GitLab.com settings: Project and group deletion"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab.com settings: Project and group deletion."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-com.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-9.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-11.md
---

# GitLab.com settings

> Source: https://docs.gitlab.com/user/gitlab_com · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab.com settings: Project and group deletion.

## Project and group deletion

Settings related to the deletion of projects and groups.

### Delayed group deletion

- [Moved](https://gitlab.com/groups/gitlab-org/-/work_items/17208) from GitLab Premium to GitLab Free in GitLab 18.0.
- Deletion period [changed](https://gitlab.com/groups/gitlab-org/-/work_items/17375) from seven days to 30 days in GitLab 18.0.2.

Groups are permanently deleted after a 30-day delay.

See how to [view and restore groups marked for deletion](by-subject/gitlab/user/gitlab-user-group.md).

### Delayed project deletion

- [Moved](https://gitlab.com/groups/gitlab-org/-/work_items/17208) from GitLab Premium to GitLab Free in 18.0.
- [Increased deletion period](https://gitlab.com/groups/gitlab-org/-/work_items/17375) from seven-days to 30 days in 18.0.2.

Projects are permanently deleted after a 30-day delay.

See how to [view and restore projects marked for deletion](by-subject/gitlab/user/gitlab-user-project-working-with-projects.md).

### Dormant project deletion

[Dormant project deletion](https://docs.gitlab.com/administration/dormant_project_deletion.md) is disabled on GitLab.com.

## Package registry limits

The [maximum file size](https://docs.gitlab.com/administration/instance_limits.md#file-size-limits)
for a package uploaded to the [GitLab package registry](https://docs.gitlab.com/packages/package_registry/_index.md)
varies by format:

| Package type           | GitLab.com                         |
|------------------------|------------------------------------|
| Conan                  | 5 GB                               |
| Generic                | 5 GB                               |
| Helm                   | 5 MB                               |
| Machine learning model | 10 GB (uploads are capped at 5 GB) |
| Maven                  | 5 GB                               |
| npm                    | 5 GB                               |
| NuGet                  | 5 GB                               |
| PyPI                   | 5 GB                               |
| Terraform              | 1 GB                               |

## Puma

GitLab.com uses the default of 60 seconds for [Puma request timeouts](https://docs.gitlab.com/administration/operations/puma.md#change-the-worker-timeout).

## Rate limits on GitLab.com

Rate limits on GitLab.com vary by subscription plan and apply both per user and per top-level
group. Each plan has an hourly limit that governs your usage and a per-minute burst limit, and the
hourly limit takes precedence. Authenticated requests receive your plan's full allowance.

For each plan's limits, when they take effect, and how to handle a 429 Too Many Requests
response, see [GitLab.com rate limits](by-subject/gitlab/user/gitlab-user-gitlab-com-rate-limits.md).

## Sidekiq

GitLab.com runs [Sidekiq](https://sidekiq.org) as an [external process](https://docs.gitlab.com/administration/sidekiq/_index.md)
for Ruby job scheduling.

The current settings are in the
[GitLab.com Kubernetes pod configuration](https://gitlab.com/gitlab-com/gl-infra/k8s-workloads/gitlab-com/-/blob/master/releases/gitlab/values/gprd.yaml.gotmpl).

## SSH keys and authentication

Settings related to authentication with SSH. For information about maximum connections,
see [SSH maximum number of connections](by-subject/gitlab/user/gitlab-user-gitlab-com-rate-limits.md).

## Alternative SSH port

GitLab.com can be reached by using a
[different SSH port](https://about.gitlab.com/blog/gitlab-dot-com-now-supports-an-alternate-git-plus-ssh-port/) for git+ssh.

| Setting    | Value               |
|------------|---------------------|
| Hostname | altssh.gitlab.com |
| Port     | 443               |

An example ~/.ssh/config is the following:

```plaintext
Host gitlab.com
  Hostname altssh.gitlab.com
  User git
  Port 443
  PreferredAuthentications publickey
  IdentityFile ~/.ssh/gitlab
```
