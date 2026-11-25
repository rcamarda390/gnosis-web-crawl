---
title: "Objectives and key results (OKR): Prevent truncating descriptions with Read more"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/okrs
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Objectives and key results (OKR): Prevent truncating descriptions with Read more."
relates_to:
  - by-subject/gitlab/user/gitlab-user-okrs.md
  - by-subject/gitlab/user/gitlab-user-okrs-3.md
---

# Objectives and key results (OKR)

> Source: https://docs.gitlab.com/user/okrs · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Objectives and key results (OKR): Prevent truncating descriptions with Read more.

## Prevent truncating descriptions with Read more

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/181184) in GitLab 17.10.

If an OKR description is long, GitLab displays only part of it.
To see the whole description, you must select.
This truncation makes it easier to find other elements on the page without scrolling through lengthy text.

To change whether descriptions are truncated:

1. On an objective or key result, in the upper-right corner, select .
1. Select.
1. Toggle according to your preference.

This setting is remembered and affects all issues, tasks, epics, objectives, and key results.

## Hide the right sidebar

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/181184) in GitLab 17.10.

Attributes are shown in a sidebar to the right of the description when space allows.
To hide the sidebar and increase space for the description:

1. On an objective or key result, in the upper-right corner, select .
1. Select.
1. Select.

This setting is remembered and affects all issues, tasks, epics, objectives, and key results.

To show the sidebar again:

- Repeat the previous steps and select.

## View OKR system notes

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/378949) in GitLab 15.7 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named work_items_mvc_2. Disabled by default.
- [Moved](https://gitlab.com/gitlab-org/gitlab/-/issues/378949) to feature flag named work_items_mvc in GitLab 15.8. Disabled by default.
- Feature flag [changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/144141) from work_items_mvc to work_items_beta in GitLab 16.10.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.
- Feature flag work_items_beta [removed](https://gitlab.com/gitlab-com/gl-infra/production/-/issues/17549) in GitLab 18.6.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.

You can view all the [system notes](by-subject/gitlab/user/gitlab-user-project-system-notes.md) related to the OKR. By default they are sorted by.
You can always change the sorting order to, which is remembered across sessions.

## Comments and threads

You can add [comments](by-subject/gitlab/user/gitlab-user-discussions.md) and reply to threads in OKRs.

## Assign users

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

To show who is responsible for an OKR, you can assign users to it.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.

To change the assignee on an OKR:

1. Open the objective or key result that you want to edit.
1. Next to, select.
1. From the dropdown list, select the users to add as an assignee.
1. Select any area outside the dropdown list.

## Assign labels

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role for the project.

Use [labels](by-subject/gitlab/user/gitlab-user-project-labels.md) to organize OKRs among teams.

To add labels to an OKR:

1. Open the objective or key result that you want to edit.
1. Next to, select.
1. From the dropdown list, select the labels to add.
1. Select any area outside the dropdown list.
