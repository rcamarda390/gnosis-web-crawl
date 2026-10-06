---
title: "Requirements management"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/requirements
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Requirements management."
relates_to: ["gitlab-user-project-requirements-2"]
---

# Requirements management

> Source: https://docs.gitlab.com/user/project/requirements · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Requirements management.

{{< details >}}

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

With requirements, you can set criteria to check your products against. They can be based on users,
stakeholders, system, software, or anything else you find important to capture.

A requirement is an artifact in GitLab that describes the specific behavior of your product.
Requirements are long-lived and don't disappear unless manually cleared.

If an industry standard requires that your application has a certain feature or behavior, you can
[create a requirement](#create-a-requirement) to reflect this.
When a feature is no longer necessary, you can [archive the related requirement](#archive-a-requirement).

<i class="fa-youtube-play" aria-hidden="true"></i>
For an overview, see [Requirements Management](https://www.youtube.com/watch?v=uSS7oUNSEoU).
<!-- Video published on 2020-04-09 -->

<i class="fa-youtube-play" aria-hidden="true"></i>
For a more in-depth walkthrough see [GitLab Requirements Traceability Walkthrough](https://youtu.be/VIiuTQYFVa0).
<!-- Video published on 2020-02-12 -->

![The requirements list view with tabs displaying open, archived, and all requirements.](img/requirements_list_v13_5.png)

## Create a requirement

{{< history >}}

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

{{< /history >}}

A paginated list of requirements is available in each project, and there you
can create a new requirement.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role.

To create a requirement:

1. In a project, go to **Plan** > **Requirements**.
1. Select **New requirement**.
1. Enter a title and description and select **New requirement**.

![The requirement form in a right-side panel, where you enter a title and description.](img/requirement_create_v13_5.png)

You can see the newly created requirement at the top of the list, with the requirements
list being sorted by creation date, in descending order.

## View a requirement

You can view a requirement from the list by selecting it.

![An example of a selected requirement](img/requirement_view_v13_5.png)

To edit a requirement while viewing it, select the **Edit** icon ({{< icon name="pencil" >}})
next to the requirement title.

## Edit a requirement

{{< history >}}

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

{{< /history >}}

You can edit a requirement from the requirements list page.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role or be the author or assignee of the requirement.

To edit a requirement:

1. From the requirements list, select the **Edit** icon ({{< icon name="pencil" >}}).
1. Update the title and description in the text input field. You can also mark a
   requirement as satisfied in the edit form by using the checkbox **Satisfied**.
1. Select **Save changes**.

## Archive a requirement

{{< history >}}

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169256) the minimum user role from Reporter to Planner in GitLab 17.7.

{{< /history >}}

You can archive an open requirement while
you're in the **Open** tab.

Prerequisites:

- You must have the Planner, Reporter, Developer, Maintainer, or Owner role or be the author or assignee of the requirement.

To archive a requirement, select **Archive** ({{< icon name="archive" >}}).

As soon as a requirement is archived, it no longer appears in the **Open** tab.
