---
title: "Project integrations"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Project integrations."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-2.md
---

# Project integrations

> Source: https://docs.gitlab.com/user/project/integrations · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Project integrations.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

> [!note]
> For administrator documentation, see [project integration administration](https://docs.gitlab.com/administration/settings/project_integration_management.md).

You can integrate with external applications to add functionality to GitLab.

You can:

- Set default settings for an integration that groups and projects inherit.
- Choose default or custom settings for an integration in a project or group.

## Default settings for an integration

Default settings for an integration are set for an organization or a group.
Groups and projects in that organization or group inherit them.
Default settings are inherited in this order: organization, then group, then project.
To set default settings for an organization, see
[integration administration](https://docs.gitlab.com/administration/settings/project_integration_management.md#configure-default-settings-for-an-integration).

## Manage group default settings for a project integration

Prerequisites:

- You must have the Owner role for the group.

To manage the group default settings for a project integration:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Settings > Integrations.
1. Select an integration.
1. Complete the fields.
1. Select Save changes.

> [!warning]
> This might affect all or most of the subgroups and projects belonging to the group. Review the details below.

If this is the first time you are setting up group settings for an integration:

- The integration is enabled for all subgroups and projects belonging to the group that don't already have
  this integration configured, if you have the Enable integration toggle turned on in the group settings.
- Subgroups and projects that already have the integration configured are not affected, but can choose to use
  the inherited settings at any time.

When you make further changes to the group defaults:

- They are immediately applied to all subgroups and projects belonging to the group that have the integration
  set to use default settings.
- They are immediately applied to newer subgroups and projects, even those created after you last saved defaults for the
  integration. If your group default setting has the Enable integration toggle turned on,
  the integration is automatically enabled for all such subgroups and projects.
- Subgroups and projects with custom settings selected for the integration are not immediately affected and
  may choose to use the latest defaults at any time.

If both the organization and the group have default settings for the same integration,
projects in the group use the group settings.

Only the entire settings for an integration can be inherited. Per-field inheritance
is proposed in [epic 2137](https://gitlab.com/groups/gitlab-org/-/work_items/2137).

## Remove a group default setting

Prerequisites:

- You must have the Owner role for the group.

To remove a group default setting:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Settings > Integrations.
1. Select an integration.
1. Select Reset and confirm.

Resetting a group default setting removes integrations that use default settings and belong to a project or subgroup of the group.
