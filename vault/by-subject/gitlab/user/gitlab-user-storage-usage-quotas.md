---
title: "Storage"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/storage_usage_quotas
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Storage."
relates_to: ["gitlab-user-storage-usage-quotas-2"]
---

# Storage

> Source: https://docs.gitlab.com/user/storage_usage_quotas · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Storage.

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com

{{< /details >}}

GitLab projects have a storage limit for their Git repository and Large File Storage (LFS).
Only the project's repository and LFS are included in the storage limit.
The container registry, package registry, and build artifacts are not included in the limit.

When a project's repository and LFS exceed the limit, the project is set to a [read-only state](read_only_namespaces.md)
and some actions become restricted.

## Free limit

{{< details >}}

- Tier: Free

{{< /details >}}

Each project in a Free tier namespace on GitLab.com has 10 GiB of free storage.

To increase storage of the project's repository and LFS to more than 10 GiB,
you must purchase more storage.

## Fixed project limit

{{< details >}}

- Tier: Premium, Ultimate

{{< /details >}}

Each project in a Premium or Ultimate tier on GitLab.com has 500 GiB of storage.

When a project exceeds the storage limit, owners of the group and top-level namespace
receive notifications through the UI and email.

To manage storage usage, contact your account team or GitLab Support.

## Expired storage

Expired storage can exist when purchased storage is not de-provisioned at the end of your subscription period.
If you experience an unexpected drop in purchased storage, expired storage could have been
removed from your account.
For more information and solutions, contact support.

## View storage

{{< details >}}

- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

You can view the following statistics for storage usage in projects and namespaces:

- Storage usage that exceeds the GitLab.com storage limit or [GitLab Self-Managed storage limits](../administration/settings/account_and_limit_settings.md#repository-size-limit).
- Available purchased storage for GitLab.com.

Prerequisites:

- To view storage usage for a project, you must have the Maintainer or Owner role for the project or Owner role for the namespace.
- To view storage usage for a group namespace, you must have the Owner role for the namespace.

To view storage:

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Settings** > **Usage quotas**.
1. Select the **Storage** tab to see namespace storage usage.
1. To view storage usage for a project, in the table at the bottom, select a project. Storage usage is updated every 90 minutes.

If your namespace shows `'Not applicable.'`, push a commit to any project in the
namespace to recalculate the storage.

Storage and network usage is calculated with the binary measurement system (1024 unit multiples).
Storage usage is displayed in kibibytes (KiB), mebibytes (MiB),
or gibibytes (GiB). 1 KiB is 2<sup>10</sup> bytes (1024 bytes),
1 MiB is 2<sup>20</sup> bytes (1024 kibibytes), and 1 GiB is 2<sup>30</sup> bytes (1024 mebibytes).

## View project fork storage usage

A cost factor is applied to the storage consumed by project forks so that forks consume less namespace storage than their actual size. The cost factors for forks storage reduction applies only to namespace storage. It does not apply to project repository storage limits.

To view the amount of namespace storage the fork has used:

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Settings** > **Usage quotas**.
1. Select the **Storage** tab. The **Total** column displays the amount of namespace storage used by the fork as a portion of the actual size of the fork on disk.

The cost factor applies to the project repository, LFS objects, job artifacts, packages, snippets, and the wiki.

The cost factor does not apply to private forks in namespaces on the Free plan.
