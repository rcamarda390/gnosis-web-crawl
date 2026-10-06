---
title: "Customer relations management (CRM)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/crm
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Customer relations management (CRM)."
relates_to: ["gitlab-user-crm-2"]
---

# Customer relations management (CRM)

> Source: https://docs.gitlab.com/user/crm · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Customer relations management (CRM).

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

{{< history >}}

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

{{< /history >}}

> [!note]
> This feature is not under active development, but
> [community contributions](https://about.gitlab.com/community/contribute/) are welcome.
> To determine if the feature meets your needs, see the open work items in [epic 5323](https://gitlab.com/groups/gitlab-org/-/epics/5323).

With customer relations management (CRM) you can create a record of contacts
(individuals) and organizations (companies) and relate them to work items.

By default, contacts and organizations can only be created for top-level groups.
To create contacts and organizations in other groups, [assign the group as a contact source](#configure-the-contact-source).

You can use contacts and organizations to tie work to customers for billing and reporting purposes.
For more information about what is planned for the future, see [issue 2256](https://gitlab.com/gitlab-org/gitlab/-/issues/2256).

## Permissions

| Permission                         | Guest | Planner | Group Reporter | Group Developer, Maintainer, and Owner |
|------------------------------------|-------|---------|----------------|----------------------------------------|
| View contacts/organizations        |       | ✓       | ✓              | ✓                                      |
| View work item contacts            |       | ✓       | ✓              | ✓                                      |
| Add/remove work item contacts      |       | ✓       | ✓              | ✓                                      |
| Create/edit contacts/organizations |       |         |                | ✓                                      |

## Enable customer relations management (CRM)

Customer relations management features are turned on for a group.
To use CRM features in a subgroup, you must also turn them on for
the subgroup.

To turn on customer relations management in a group or subgroup:

1. In the top bar, select **Search or go to** and find your group or subgroup.
1. Select **Settings** > **General**.
1. Expand **Permissions and group features**.
1. Select **Customer relations is enabled**.
1. Select **Save changes**.

## Configure the contact source

{{< history >}}

- [Available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/167475) in GitLab 17.6.

{{< /history >}}

By default, contacts are sourced from a work item's top-level group.

The contact source for a group applies to all subgroups,
unless they have a contact source configured.

To configure the contact source for a group or subgroup:

1. In the top bar, select **Search or go to** and find your group or subgroup.
1. Select **Settings** > **General**.
1. Expand **Permissions and group features**.
1. Select **Contact source** > **Search for a group**.
1. Select the group from which you wish to source contacts.
1. Select **Save changes**.
