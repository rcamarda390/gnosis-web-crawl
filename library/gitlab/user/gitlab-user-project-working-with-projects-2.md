---
title: "Manage projects: View projects you work with"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/working_with_projects
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Manage projects: View projects you work with."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-working-with-projects.md
  - by-subject/gitlab/user/gitlab-user-project-working-with-projects-3.md
---

# Manage projects

> Source: https://docs.gitlab.com/user/project/working_with_projects · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage projects: View projects you work with.

## View projects you work with

- [Introduced](https://gitlab.com/groups/gitlab-org/-/work_items/13066) in GitLab 17.9 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named your_work_projects_vue. Disabled by default.
- [Changed](https://gitlab.com/groups/gitlab-org/-/work_items/13066) tab label from Yours to Member in GitLab 17.9 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named your_work_projects_vue. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/465889) in GitLab 17.10. Feature flag your_work_projects_vue removed.

To view the projects you have interacted with:

1. In the top bar, select Search or go to.
1. Select View all my projects.
1. Optional. Select a tab to filter which projects are displayed:
   - Contributed: Projects where you have:
     - Created issues, merge requests, or epics
     - Commented on issues, merge requests, or epics
     - Closed issues, merge requests, or epics
     - Pushed commits
     - Approved merge requests
     - Merged merge requests
   - Starred: Projects you have starred
   - Personal: Projects created under your personal namespace
   - Member: Projects you are a member of
   - Inactive: Archived projects and projects pending deletion

You can also view your starred and personal projects from your personal profile:

1. In the upper-right corner, select your avatar and then your username.
1. In the left sidebar, select Starred projects or Personal projects.

## View inactive projects

- [Changed](https://gitlab.com/groups/gitlab-org/-/work_items/13066) tab label from "Pending deletion" to "Inactive" in GitLab 17.9 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named your_work_projects_vue. Disabled by default.
- [Changed tab label generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/465889) in GitLab 17.10. Feature flag your_work_projects_vue removed.
- [Moved](https://gitlab.com/groups/gitlab-org/-/work_items/17208) from GitLab Premium to GitLab Free in GitLab 18.0.
- [Enabled](https://gitlab.com/gitlab-org/gitlab/-/issues/536244) for projects in personal namespaces in GitLab 18.0.

A project is inactive when it is either pending deletion or it has been archived.

To view all inactive projects:

1. Select either:
   - View all my projects, to filter your projects.
   - Explore, to filter all projects you can access.
1. Select the Inactive tab.

Each inactive project in the list displays a badge to indicate that the project is either
archived or pending deletion.

If the project is pending deletion, the list also shows:

- The time the project is scheduled for final deletion.
- A Restore action. When you restore a project:
  - The Pending deletion label is removed. The project is no longer scheduled for deletion.
  - The project is removed from the Inactive tab.

## View only projects you own

To view only the projects you are the owner of:

1. In the top bar, select Search or go to.
1. Select either:
   - View all your projects, to filter your projects.
   - Explore, to filter all projects you can access.
1. Above the list of projects, select Search or filter results.
1. From the Role dropdown list, select Owner.

## View project activity

You can view the most recent actions taken in a project:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Manage > Activity.
1. Optional. To filter activity by contribution type, select a tab:

   - All: All contributions by project members.
   - Push events: Push events in the project.
   - Merge events: Accepted merge requests in the project.
   - Issue events: Issues opened and closed in the project.
   - Comments: Comments posted by project members.
   - Designs: Designs added, updated, and removed in the project.
   - Team: Members who joined and left the project.

1. Optional. To subscribe to an RSS feed of this activity, select the feed symbol
   .

GitLab removes project activity events older than three years from the events table for performance reasons.
