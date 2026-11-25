---
title: "Milestones: Close a milestone"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/milestones
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Milestones: Close a milestone."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-milestones.md
  - by-subject/gitlab/user/gitlab-user-project-milestones-2.md
  - by-subject/gitlab/user/gitlab-user-project-milestones-4.md
---

# Milestones

> Source: https://docs.gitlab.com/user/project/milestones · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Milestones: Close a milestone.

## Close a milestone

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

A milestone closes after its due date.
You can also close a milestone manually.

When a milestone is closed, its open issues remain open.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project or group the milestone belongs to.

To close a milestone:

1. In the top bar, select Search or go to and find your project or group.
1. In the left sidebar, select Plan > Milestones.
1. Either:
   - Next to the milestone you want to close, select Milestone actions > Close.
   - Select the milestone title, and then select Close.

## Delete a milestone

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project or group the milestone belongs to.

To delete a milestone:

1. In the top bar, select Search or go to and find your project or group.
1. In the left sidebar, select Plan > Milestones.
1. Either:
   - Next to the milestone you want to delete, select Milestone actions > Delete.
   - Select the milestone title, and then select Milestone actions > Delete.
1. Select Delete milestone.

## Promote a project milestone to a group milestone

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

If you are expanding the number of projects in a group, you might want to share the same milestones
among this group's projects.
You can promote project milestones to the parent group to
make them available to other projects in the same group.

Promoting a milestone merges all project milestones across all projects in this group with the same
name into a single group milestone.
All issues and merge requests that were previously assigned to one of these project
milestones become assigned to the new group milestone.

> [!warning]
> This action cannot be reversed and the changes are permanent.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the group.

To promote a project milestone:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Plan > Milestones.
1. Either:
   - Next to the milestone you want to promote, select Milestone actions > Promote.
   - Select the milestone title, and then select Milestone actions > Promote.
1. Select Promote Milestone.

## Assign a milestone to an item

- Assigning milestones to epics [introduced](https://gitlab.com/groups/gitlab-org/-/work_items/329) in GitLab 18.2.

Every issue, epic, or merge request can be assigned one milestone.
The milestones are visible on every issue and merge request page, on the right sidebar.
They are also visible in the work item board.

To assign or unassign a milestone:

1. View an issue, an epic, or a merge request.
1. In the right sidebar, next to Milestones, select Edit.
1. In the Assign milestone list, search for a milestone by typing its name.
   You can select from both project and group milestones.
1. Select the milestone you want to assign.

To assign or unassign a milestone, you can also:

- Use the [/milestone quick action](by-subject/gitlab/user/gitlab-user-project-quick-actions.md) in a comment or description
- Drag an issue to a [milestone list](https://docs.gitlab.com/user/issue_board.md#milestone-lists) in a board
- [Bulk edit issues](https://docs.gitlab.com/user/issues/managing_issues.md#bulk-edit-issues) from the issues list
