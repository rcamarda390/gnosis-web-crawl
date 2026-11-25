---
title: "GitLab.com settings"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab.com settings."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-com-2.md
---

# GitLab.com settings

> Source: https://docs.gitlab.com/user/gitlab_com · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab.com settings.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com

These settings are used on GitLab.com, and are available to
[GitLab.com](https://about.gitlab.com/pricing/) customers.

See some of these settings on the
[instance configuration page for GitLab.com](https://gitlab.com/help/instance_configuration).

## Account and limit settings

GitLab.com uses these account limits. If a setting is not listed,
the default value [is the same as for GitLab Self-Managed instances](https://docs.gitlab.com/administration/settings/account_and_limit_settings.md):

## Account and limit settings (cont. 1)

| Setting                                                                                                                                                                                                            | GitLab.com default |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| [Repository size including LFS](by-subject/gitlab/user/gitlab-user-storage-usage-quotas.md) - Free                                                                                                                                      | 10 GiB             |
| [Repository size including LFS](by-subject/gitlab/user/gitlab-user-storage-usage-quotas.md) - Premium and Ultimate                                                                                                             | 500 GiB            |
| [Maximum import size](https://docs.gitlab.com/project/settings/import_export.md#import-a-project-and-its-data)                                                                                                                          | 5 GiB              |
| [Maximum export size](https://docs.gitlab.com/project/settings/import_export.md#export-a-project-and-its-data)                                                                                                                          | 40 GiB             |
| [Maximum remote file size for imports from external object storages](https://docs.gitlab.com/administration/settings/import_and_export_settings.md#maximum-remote-file-size-for-imports)                                             | 10 GiB             |
| [Maximum download file size when importing from source GitLab instances by direct transfer](https://docs.gitlab.com/administration/settings/import_and_export_settings.md#maximum-download-file-size-for-imports-by-direct-or-offline-transfer) | 5 GiB              |
