---
title: "Groups: Add projects to a group"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/group
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Groups: Add projects to a group."
relates_to:
  - by-subject/gitlab/user/gitlab-user-group.md
  - by-subject/gitlab/user/gitlab-user-group-7.md
---

# Groups

> Source: https://docs.gitlab.com/user/group · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Groups: Add projects to a group.

## Add projects to a group

You can add a new project to a group in two ways:

- Select a group, and then select New project. You can then continue [creating your project](by-subject/gitlab/user/gitlab-user-project.md).
- While you are creating a project, select a group from the dropdown list.

Select group

### Specify who can add projects to a group

By default, users with at least the:

- Developer role can create projects under a group. This default can be changed.
- Maintainer role can fork projects into a group. This default prevents users with the Developer role from forking projects that
  contain protected branches and cannot be changed.

To specify which roles can create projects in a group:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Settings > General.
1. Expand the Permissions and group features section.
1. From Minimum role required to create projects, select an option.
1. Select Save changes.

For more information about changing this setting globally, see [default minimum role required to create projects](https://docs.gitlab.com/administration/settings/visibility_and_access_controls.md#define-which-roles-can-create-projects).
