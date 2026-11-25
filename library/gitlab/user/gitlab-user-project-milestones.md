---
title: "Milestones"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/milestones
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Milestones."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-milestones-2.md
---

# Milestones

> Source: https://docs.gitlab.com/user/project/milestones · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Milestones.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Milestones help track and organize work in GitLab.
Milestones:

- Group related issues, epics, and merge requests to track progress toward a goal.
- Support time-based planning with optional start and due dates.
- Work alongside iterations to track concurrent timeboxes.
- Track releases and generate release evidence.
- Apply to projects and groups.

Milestones can belong to a [project](by-subject/gitlab/general/gitlab-user.md) or [group](by-subject/gitlab/user/gitlab-user-group.md).
Project milestones apply to issues and merge requests in that project only.
Group milestones apply to any issue, epic, or merge request in that group's projects.

For information about project and group milestones API, see:

- [Project milestones API](https://docs.gitlab.com/api/milestones.md)
- [Group milestones API](https://docs.gitlab.com/api/group_milestones.md)

## Milestones as releases

Milestones can be used to track releases. To do so:

1. Set the milestone due date to represent the release date of your release.
   If you do not have a defined start date for your release cycle, you can leave the milestone start
   date blank.
1. Set the milestone title to the version of your release, such as Version 9.4.
1. Add issues to your release by selecting the milestone from the issue's right sidebar.

Additionally, to automatically generate release evidence when you create your release, integrate
milestones with the [releases feature](by-subject/gitlab/user/gitlab-user-project-releases.md).

## Project milestones and group milestones

A milestone can belong to [project](by-subject/gitlab/general/gitlab-user.md) or [group](by-subject/gitlab/user/gitlab-user-group.md).

You can assign project milestones to issues or merge requests in that project only.
You can assign group milestones to any issue, epic, or merge request of any project in that group.

For information about project and group milestones API, see:

- [Project milestones API](https://docs.gitlab.com/api/milestones.md)
- [Group milestones API](https://docs.gitlab.com/api/group_milestones.md)

## View project or group milestones

To view the milestone list:

1. In the top bar, select Search or go to and find your project or group.
1. In the left sidebar, select Plan > Milestones.

In a project, GitLab displays milestones that belong to the project.
In a group, GitLab displays milestones that belong to the group and all projects and subgroups in the group.

## View milestones in a project with issues turned off

If a project has issue tracking
[turned off](by-subject/gitlab/user/gitlab-user-project-settings.md),
to get to the milestones page, enter its URL.

To do so:

1. Go to your project.
1. Add: /-/milestones to your project URL.
   For example https://gitlab.com/gitlab-org/sample-data-templates/sample-gitlab-project/-/milestones.

Alternatively, this project's issues are visible in the group's milestone page.

Improving this experience is tracked in [issue 339009](https://gitlab.com/gitlab-org/gitlab/-/issues/339009).

## View all milestones

You can view all the milestones you have access to in the entire GitLab namespace.
You might not see some milestones because they're in projects or groups you're not a member of.

To do so:

1. In the top bar, select Search or go to.
1. Select Your work.
1. In the left sidebar, select Milestones.
