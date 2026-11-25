---
title: "Storage: Excess storage usage"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/storage_usage_quotas
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Storage: Excess storage usage."
relates_to:
  - by-subject/gitlab/user/gitlab-user-storage-usage-quotas.md
  - by-subject/gitlab/user/gitlab-user-storage-usage-quotas-3.md
---

# Storage

> Source: https://docs.gitlab.com/user/storage_usage_quotas · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Storage: Excess storage usage.

## Excess storage usage

- Tier: Free

Excess storage usage is the amount that exceeds the 10 GiB free storage of a project's repository and LFS. If no purchased storage is available,
the project is set to a read-only state. You cannot push changes to a read-only project.

To remove the read-only state, you must purchase more storage for the namespace.
After the purchase has completed, the read-only state is removed and projects are automatically
restored. The amount of available purchased storage must always
be greater than zero.

The Storage tab of the Usage quotas page displays the following:

- Purchased storage available is running low.
- Projects that are at risk of becoming read-only if purchased storage available is zero.
- Projects that are read-only because purchased storage available is zero. Read-only projects are
  marked with an information icon beside their name.

The total storage includes the free and excess storage purchased.
The remaining excess storage is expressed as a percentage and calculated as:
100 % - ((excess storage used - excess storage purchased) × 100).

## Excess storage example

The following example describes an excess storage scenario for projects in a namespace:

| Repository | Storage used | Excess storage | Quota  | Status               |
|------------|--------------|----------------|--------|----------------------|
| Red | 10 GiB | 0 GiB | 10 GiB | Read-only |
| Blue       | 8 GiB         | 0 GiB           | 10 GiB  | Not read-only        |
| Green | 10 GiB | 0 GiB | 10 GiB | Read-only |
| Yellow     | 2 GiB         | 0 GiB           | 10 GiB  | Not read-only        |
| Totals | 30 GiB    | 0 GiB       | -      | -                    |

The Red and Green projects are read-only because their repositories and LFS have reached the quota. In this
example, no additional storage has yet been purchased.

To remove the read-only state from the Red and Green projects, 50 GiB additional storage is purchased.

If some projects' repositories and LFS grow past the 10 GiB quota, the available purchased storage decreases.

| Repository | Storage used | Excess storage | Quota   | Status            |
|------------|--------------|----------------|---------|-------------------|
| Red        | 15 GiB        | 5 GiB         | 10 GiB  | Not read-only     |
| Blue       | 14 GiB        | 4 GiB         | 10 GiB  | Not read-only     |
| Green      | 11 GiB        | 1 GiB         | 10 GiB  | Not read-only     |
| Yellow     | 5 GiB         | 0 GiB         | 10 GiB  | Not read-only     |
| Totals | 45 GiB    | 10 GiB    | -       | -                 |

In this example:

- Available purchased storage is 40 GiB: 50 GiB (purchased storage) - 10 GiB (total excess storage used). Consequently, the projects are no longer read-only.
- Excess storage usage is 20%: 10 GiB / 50 GiB × 100.
- Remaining purchased storage is 80%.

## Manage storage usage

To manage your storage, if you are a namespace Owner of a Free GitLab.com namespace,
you can purchase more storage for the namespace.

In the Premium and Ultimate tier, depending on your role, you can also
[reduce repository size](https://docs.gitlab.com/user/project/repository/repository_size.md#methods-to-reduce-repository-size).
To automate storage usage analysis and management, see [storage management automation](by-subject/gitlab/user/gitlab-user-storage-management-automation.md).

In addition to managing your storage usage you can consider these options for increased consumables:

- If you are eligible, apply for a [community program subscription](https://docs.gitlab.com/subscriptions/community_programs.md):
  - GitLab for Education
  - GitLab for Open Source
  - GitLab for Startups
- Consider a [GitLab Self-Managed subscription](https://docs.gitlab.com/subscriptions/manage_subscription.md), which does not have storage limits.
- [Talk to an expert](https://page.gitlab.com/usage_limits_help.html) for more information about your options.

Storage subscriptions renew automatically each year.
You can [turn off automatic subscription renewal](https://docs.gitlab.com/subscriptions/manage_subscription.md#turn-off-automatic-subscription-renewal).
