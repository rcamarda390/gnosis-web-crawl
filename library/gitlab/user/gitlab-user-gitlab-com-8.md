---
title: "GitLab.com settings: GitLab Pages"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab.com settings: GitLab Pages."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-com.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-7.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-9.md
---

# GitLab.com settings

> Source: https://docs.gitlab.com/user/gitlab_com · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab.com settings: GitLab Pages.

## GitLab Pages

Some settings for [GitLab Pages](by-subject/gitlab/user/gitlab-user-project-pages.md) differ from the
[defaults for GitLab Self-Managed](https://docs.gitlab.com/administration/pages/_index.md):

| Setting                                                | GitLab.com |
|--------------------------------------------------------|------------|
| Domain name                                            | gitlab.io |
| IP address                                             | 35.185.44.232 |
| Support for custom domains | Yes |
| Support for TLS certificates | Yes |
| Maximum site size                                      | 1 GB       |
| Number of custom domains for each GitLab Pages website | 150        |

The maximum size of your Pages site depends on the maximum artifact size,
which is part of the GitLab CI/CD settings.

[Rate limits](by-subject/gitlab/user/gitlab-user-gitlab-com-rate-limits.md) also exist for GitLab Pages.

## GitLab.com at scale

In addition to the GitLab Enterprise Edition Linux package install, GitLab.com uses
the following applications and settings to achieve scale. All settings are
publicly available, as [Kubernetes configuration](https://gitlab.com/gitlab-com/gl-infra/k8s-workloads/gitlab-com)
or [Chef cookbooks](https://gitlab.com/gitlab-cookbooks).

### Consul

Service discovery:

- [gitlab-cookbooks / gitlab_consul · GitLab](https://gitlab.com/gitlab-cookbooks/gitlab_consul)

### Fluentd

We use Fluentd to unify our GitLab logs:

- [gitlab-cookbooks / gitlab_fluentd · GitLab](https://gitlab.com/gitlab-cookbooks/gitlab_fluentd)

### Grafana

For the visualization of monitoring data:

- [gitlab-cookbooks / gitlab-grafana · GitLab](https://gitlab.com/gitlab-cookbooks/gitlab-grafana)

### HAProxy

High Performance TCP/HTTP Load Balancer:

- [gitlab-cookbooks / gitlab-haproxy · GitLab](https://gitlab.com/gitlab-cookbooks/gitlab-haproxy)

### Prometheus

Prometheus completes our monitoring stack:

- [gitlab-cookbooks / gitlab-prometheus · GitLab](https://gitlab.com/gitlab-cookbooks/gitlab-prometheus)

### Sentry

Open source error tracking:

- [gitlab-cookbooks / gitlab-sentry · GitLab](https://gitlab.com/gitlab-cookbooks/gitlab-sentry)

## GitLab-hosted runners

Use GitLab-hosted runners to run your CI/CD jobs on GitLab.com and GitLab Dedicated to seamlessly
build, test, and deploy your application on different environments.

For more information, see [GitLab-hosted runners](by-subject/gitlab/ci/gitlab-ci-runners.md).

## Hostname list

Add these hostnames when you configure allow-lists in local HTTP(S) proxies,
or other web-blocking software that governs end-user computers. Pages on
GitLab.com load content from these hostnames:

- gitlab.com
- *.gitlab.com
- *.gitlab-static.net
- *.gitlab.io
- *.gitlab.net

Documentation and GitLab company pages served over docs.gitlab.com and about.gitlab.com
also load certain page content directly from common public CDN hostnames.

### Container registry hostname list

Add these additional hostnames to your allow-lists if you pull images from registry.gitlab.com:

- *.storage.googleapis.com
- *.cdn.registry.gitlab-static.net

## Imports

GitLab.com uses settings to limit importing data into GitLab.

### Default import sources

The [import sources](by-subject/gitlab/user/gitlab-user-import.md) (migration tools) that are available to you by default depend on
which GitLab you use:

- GitLab.com: All available import sources are enabled by default.
- GitLab Self-Managed: No import sources are enabled by default, and must be
  [enabled](https://docs.gitlab.com/administration/settings/import_and_export_settings.md#configure-allowed-import-sources).

### Import placeholder user limits

Imports into GitLab.com limit the number of [placeholder users](https://docs.gitlab.com/import/mapping/post_migration_mapping.md#placeholder-users)
for each top-level namespace. The limits differ depending on your plan and seat count.
For more information, see the
[table of placeholder user limits for GitLab.com](https://docs.gitlab.com/import/mapping/post_migration_mapping.md#placeholder-user-limits).
