---
title: "GitLab.com settings: IP range"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab.com settings: IP range."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-com.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-8.md
  - by-subject/gitlab/user/gitlab-user-gitlab-com-10.md
---

# GitLab.com settings

> Source: https://docs.gitlab.com/user/gitlab_com · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab.com settings: IP range.

## IP range

GitLab.com uses the IP ranges 34.74.90.64/28 and 34.74.226.0/24 for traffic from its Web/API
fleet. This whole range is solely allocated to GitLab. Connections from webhooks or
repository mirroring come from these IP addresses. You should allow these connections.

- Incoming connections - GitLab.com is fronted by Cloudflare. For incoming connections to GitLab.com,
  allow CIDR blocks of Cloudflare ([IPv4](https://www.cloudflare.com/ips-v4/) and
  [IPv6](https://www.cloudflare.com/ips-v6/)).

- Outgoing connections from CI/CD runners - We don't provide static IP addresses for outgoing
  connections from CI/CD runners. However, these guidelines can help:
  - Linux GPU-enabled and Linux Arm64 runners are deployed into Google Cloud, in us-central1.
  - Other GitLab.com instance runners are deployed into Google Cloud in us-east1 and us-east5.
  - macOS runners are hosted on AWS in the us-east-1 region, with runner managers hosted on Google Cloud.

To configure an IP-based firewall, you must allow both [AWS IP address ranges](https://docs.aws.amazon.com/vpc/latest/userguide/aws-ip-ranges.html) and [Google Cloud IP address ranges](https://cloud.google.com/compute/docs/faq#find_ip_range).

See how to look up [IP address ranges or CIDR blocks for GCP](https://cloud.google.com/compute/docs/faq#find_ip_range).

## Maximum number of reviewers and assignees

Merge requests enforce these maximums:

- Maximum assignees: 200
- Maximum reviewers: 200

## Merge request limits

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/521970) in GitLab 17.10 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named merge_requests_diffs_limit. Disabled by default.
- [Enabled on GitLab.com](https://gitlab.com/gitlab-org/gitlab/-/issues/521970) in GitLab 17.10.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/537447) in GitLab 19.0. Feature flag merge_requests_diffs_limit removed.

GitLab limits each merge request to 1000 [diff versions](https://docs.gitlab.com/project/merge_requests/versions.md).
Merge requests that reach this limit cannot be updated further. Instead,
close the affected merge request and create a new merge request.

### Diff commits limit

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/527036) in GitLab 17.11 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named merge_requests_diff_commits_limit. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/537446) in GitLab 19.0. Feature flag merge_requests_diff_commits_limit removed.

GitLab limits each merge request to 1,000,000 (one million) diff commits.
Merge requests that reach this limit cannot be updated further. Instead,
close the affected merge request and create a new merge request.

## Password requirements

GitLab.com sets these requirements for passwords on new accounts and password changes:

- Minimum character length 8 characters.
- Maximum character length 128 characters.
- All characters are accepted. For example, ~, !, @, #, $, %, ^, &, *, (),
  [], _, +, =, and -.

## Group creation

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/506673) in GitLab 18.0
- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/560840) the GitLab SAAS administrator exception in GitLab 18.5

On GitLab.com, [top-level group creation](https://docs.gitlab.com/api/groups.md#create-a-group) is only allowed through the UI. Only administrators can use the API to create top-level groups.
