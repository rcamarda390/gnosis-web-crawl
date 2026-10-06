---
title: "GitLab.com settings: Backups"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_com
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab.com settings: Backups."
relates_to: ["gitlab-user-gitlab-com", "gitlab-user-gitlab-com-3"]
---

# GitLab.com settings

> Source: https://docs.gitlab.com/user/gitlab_com · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab.com settings: Backups.

## Backups

To back up an entire project on GitLab.com, you can export it:

- [Through the UI](../project/settings/import_export.md).
- [Through the API](../../api/project_import_export.md#export-a-project). You
  can also use the API to programmatically upload exports to a storage platform,
  such as Amazon S3.

With exports, be aware of
[what is and is not included](../project/settings/import_export.md#project-items-that-are-exported)
in a project export.

To back up the Git repository of a project or wiki, clone it to another computer.
All files [uploaded to a wiki after August 22, 2020](../project/wiki/_index.md#create-a-new-wiki-page)
are included when you clone a repository.

## CI/CD

GitLab.com uses these [GitLab CI/CD](../../ci/_index.md) settings.
Any settings or feature limits not listed here use the defaults listed in
the related documentation:

| Setting                                                                          | GitLab.com                                                                                                 | Default (GitLab Self-Managed) |
|----------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|-------------------------------|
| Artifacts maximum size (compressed)                                              | 1 GB                                                                                                       | See [Maximum artifacts size](../../administration/cicd/limits.md#maximum-artifacts-size). |
| Artifacts [expiry time](../../ci/yaml/_index.md#artifactsexpire_in)              | 30 days unless otherwise specified                                                                         | See [Default artifacts expiration](../../administration/settings/continuous_integration.md#set-default-artifacts-expiration). Artifacts created before June 22, 2020 have no expiry. |
| Security scan [finding](../application_security/detect/security_scanning_results.md) retention   | 30 days                                                                                                    | See [Security scan retention period](../../administration/settings/security_and_compliance.md#security-scan-retention-period). |
| Scheduled Pipeline Cron                                                          | `*/5 * * * *`                                                                                              | See [Pipeline schedules advanced configuration](../../administration/cicd/limits.md#maximum-scheduled-pipeline-frequency). |
