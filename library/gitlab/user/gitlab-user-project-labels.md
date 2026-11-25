---
title: "Labels"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/labels
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Labels."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-labels-2.md
---

# Labels

> Source: https://docs.gitlab.com/user/project/labels · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Labels.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Labels organize and track work across GitLab features.
As projects grow from small teams to large organizations, labels help you track and manage increasing volumes of work.
Labels:

- Categorize issues, merge requests, and epics with custom attributes.
- Filter content in lists and boards.
- Prioritize work items with colors and descriptive titles.
- Track priority and severity with scoped labels.
- Structure workflows through organized groupings.

## Types of labels

Use three types of labels in GitLab:

- Project labels can be assigned to issues and merge requests in that project only.
- Group labels can be assigned to issues, merge requests, and [epics](https://docs.gitlab.com/user/group/epics/_index.md)
  in any project in the selected group or its subgroups.
- Instance labels [are created](https://docs.gitlab.com/administration/labels.md) by instance
  administrators and are copied to all new projects.

## Assign and unassign labels

You can assign labels to any issue, merge request, or epic.
Each work item, such as an issue, epic, or task, can have a maximum of 100 labels.

Changed labels are immediately visible to other users, without refreshing the page, on the following:

- Epics
- Incidents
- Issues
- Merge requests

To assign or unassign a label:

1. In the Labels section of the sidebar, select Edit.
1. In the Assign labels list, search for labels by typing their names.
   You can search repeatedly to add more labels.
   The selected labels are marked with a checkmark.
1. Select the labels you want to assign or unassign.
1. To apply your changes to labels, select X next to Assign labels or select any area
   outside the label section.

Alternatively, to unassign a label, select the X on the label you want to unassign.

You can also assign and unassign labels with quick actions:

- Assign labels with [/label](by-subject/gitlab/user/gitlab-user-project-quick-actions.md).
- Remove labels with [/unlabel](by-subject/gitlab/user/gitlab-user-project-quick-actions.md).
- Remove all labels and assign new ones with [/relabel](by-subject/gitlab/user/gitlab-user-project-quick-actions.md).

## View available labels

### View project labels

To view the project's labels:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Manage > Labels.

Or:

1. View an issue or merge request.
1. In the right sidebar, in the Labels section, select Edit.
1. Select Manage project labels.

The list of labels includes both the labels created in the project and
all labels created in the project's ancestor groups. For each label, you can see the
project or group path where it was created.

### View group labels

To view the group's labels:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Manage > Labels.

Or:

1. View an epic.
1. In the right sidebar, in the Labels section, select Edit.
1. Select Manage group labels.

The list includes all labels created only in the group. It does not list any labels created in
the group's projects.

## Create a label

- Minimum role to create a label [changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) from Reporter to Planner in GitLab 17.7.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project or group.

## Create a project label

To create a project label:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Manage > Labels.
1. Select New label.
1. In the Title text box, enter a short, descriptive name for the label. You
   can also use this text box to create scoped, mutually exclusive labels.
1. Optional. In the Description text box, enter additional
   information about how and when to use this label.
1. Optional. Select a color by selecting from the available colors, or enter a hex color value for
   a specific color in the Background color text box.
1. Select Create label.
