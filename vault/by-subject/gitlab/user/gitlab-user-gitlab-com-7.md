---
title: "GitLab.com settings: GitLab-hosted runners"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab.com settings: GitLab-hosted runners."
relates_to: ["gitlab-user-gitlab-com", "gitlab-user-gitlab-com-6", "gitlab-user-gitlab-com-8"]
---

# GitLab.com settings

> Source: https://docs.gitlab.com/user/gitlab_com · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab.com settings: GitLab-hosted runners.

## GitLab-hosted runners

Use GitLab-hosted runners to run your CI/CD jobs on GitLab.com and GitLab Dedicated to seamlessly
build, test, and deploy your application on different environments.

For more information, see [GitLab-hosted runners](../../ci/runners/_index.md).

## Hostname list

Add these hostnames when you configure allow-lists in local HTTP(S) proxies,
or other web-blocking software that governs end-user computers. Pages on
GitLab.com load content from these hostnames:

- `gitlab.com`
- `*.gitlab.com`
- `*.gitlab-static.net`
- `*.gitlab.io`
- `*.gitlab.net`

Documentation and GitLab company pages served over `docs.gitlab.com` and `about.gitlab.com`
also load certain page content directly from common public CDN hostnames.

### Container registry hostname list

Add these additional hostnames to your allow-lists if you pull images from `registry.gitlab.com`:

- `*.storage.googleapis.com`
- `*.cdn.registry.gitlab-static.net`

## Imports

GitLab.com uses settings to limit importing data into GitLab.

### Default import sources

The [import sources](../import/_index.md) (migration tools) that are available to you by default depend on
which GitLab you use:

- GitLab.com: All available import sources are enabled by default.
- GitLab Self-Managed: No import sources are enabled by default, and must be
  [enabled](../../administration/settings/import_and_export_settings.md#configure-allowed-import-sources).

### Import placeholder user limits

Imports into GitLab.com limit the number of [placeholder users](../import/mapping/post_migration_mapping.md#placeholder-users)
for each top-level namespace. The limits differ depending on your plan and seat count.
For more information, see the
[table of placeholder user limits for GitLab.com](../import/mapping/post_migration_mapping.md#placeholder-user-limits).

## IP range

GitLab.com uses the IP ranges `34.74.90.64/28` and `34.74.226.0/24` for traffic from its Web/API
fleet. This whole range is solely allocated to GitLab. Connections from webhooks or
repository mirroring come from these IP addresses. You should allow these connections.

- Incoming connections - GitLab.com is fronted by Cloudflare. For incoming connections to GitLab.com,
  allow CIDR blocks of Cloudflare ([IPv4](https://www.cloudflare.com/ips-v4/) and
  [IPv6](https://www.cloudflare.com/ips-v6/)).

- Outgoing connections from CI/CD runners - We don't provide static IP addresses for outgoing
  connections from CI/CD runners. However, these guidelines can help:
  - Linux GPU-enabled and Linux Arm64 runners are deployed into Google Cloud, in `us-central1`.
  - Other GitLab.com instance runners are deployed into Google Cloud in `us-east1`.
  - macOS runners are hosted on AWS in the `us-east-1` region, with runner managers hosted on Google Cloud.

To configure an IP-based firewall, you must allow both [AWS IP address ranges](https://docs.aws.amazon.com/vpc/latest/userguide/aws-ip-ranges.html) and [Google Cloud IP address ranges](https://cloud.google.com/compute/docs/faq#find_ip_range).

See how to look up [IP address ranges or CIDR blocks for GCP](https://cloud.google.com/compute/docs/faq#find_ip_range).

## Maximum number of reviewers and assignees

Merge requests enforce these maximums:

- Maximum assignees: 200
- Maximum reviewers: 200
