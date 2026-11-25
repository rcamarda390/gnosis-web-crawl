---
title: "Requirements management"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/requirements
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Requirements management."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-requirements-2.md
---

# Requirements management

> Source: https://docs.gitlab.com/user/project/requirements · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Requirements management.

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

With requirements, you can set criteria to check your products against. They can be based on users,
stakeholders, system, software, or anything else you find important to capture.

A requirement is an artifact in GitLab that describes the specific behavior of your product.
Requirements are long-lived and don't disappear unless manually cleared.

If an industry standard requires that your application has a certain feature or behavior, you can
create a requirement to reflect this.
When a feature is no longer necessary, you can archive the related requirement.

<i class="fa-youtube-play" aria-hidden="true"></i>
For an overview, see [Requirements Management](https://www.youtube.com/watch?v=uSS7oUNSEoU).

<i class="fa-youtube-play" aria-hidden="true"></i>
For a more in-depth walkthrough see [GitLab Requirements Traceability Walkthrough](https://youtu.be/VIiuTQYFVa0).

The requirements list view with tabs displaying open, archived, and all requirements.

## Create a requirement

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

A paginated list of requirements is available in each project, and there you
can create a new requirement.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role.

To create a requirement:

1. In a project, go to >.
1. Select.
1. Enter a title and description and select.

The requirement form in a drawer.

You can see the newly created requirement at the top of the list, with the requirements
list being sorted by creation date, in descending order.

## View a requirement

You can view a requirement from the list by selecting it.

A requirement selected in the list, with its details in a drawer.

To edit a requirement while viewing it, select the icon 
next to the requirement title.

## Edit a requirement

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

You can edit a requirement from the requirements list page.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role or be the author or assignee of the requirement.

To edit a requirement:

1. From the requirements list, select the icon .
1. Update the title and description in the text input field. You can also mark a
   requirement as satisfied in the edit form by using the checkbox.
1. Select.

## Archive a requirement

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

You can archive an open requirement while
you're in the tab.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role or be the author or assignee of the requirement.

To archive a requirement, select .

As soon as a requirement is archived, it no longer appears in the tab.

## Reopen a requirement

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

You can view the list of archived requirements in the tab.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role or be the author or assignee of the requirement.

The archived requirements list view.

To reopen an archived requirement, select.

As soon as a requirement is reopened, it no longer appears in the tab.

## Search for a requirement

You can search for a requirement from the requirements list page based on the following criteria:

- Title
- Author's username
- Status (satisfied, failed, or missing)

To search for a requirement:

1. In a project, go to >.
1. Select the field. A dropdown list appears.
1. Select the requirement author or status from the dropdown list or enter plain text to search by requirement title.
1. Press <kbd>Enter</kbd> on your keyboard to filter the list.

You can also sort the requirements list by:

- Created date
- Updated date
