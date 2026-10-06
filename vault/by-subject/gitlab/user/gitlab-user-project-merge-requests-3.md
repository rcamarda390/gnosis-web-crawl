---
title: "Merge requests: Filter the list of merge requests"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/merge_requests
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Merge requests: Filter the list of merge requests."
relates_to: ["gitlab-user-project-merge-requests", "gitlab-user-project-merge-requests-2", "gitlab-user-project-merge-requests-4"]
---

# Merge requests

> Source: https://docs.gitlab.com/user/project/merge_requests · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Merge requests: Filter the list of merge requests.

## Filter the list of merge requests

{{< history >}}

- Filter by `merged by` [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/140002) in GitLab 16.9. Available only when the feature flag `mr_merge_user_filter` is enabled.
- Filter by `merged by` [generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/142666) in GitLab 17.0. Feature flag `mr_merge_user_filter` removed.
- Filter by `merged before` and `merged after` [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/209458) in GitLab 18.6.

{{< /history >}}

To filter the list of merge requests:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Code** > **Merge requests**.
1. Above the list of merge requests, select **Search or filter results**.
1. From the dropdown list, select the attribute you want to filter by. Some examples:
   - **By environment or deployment date**.
   - **ID**: Enter filter `#30` to return only merge request 30.
   - User filters:
     - **Approved by**, for merge requests already approved by a user. Premium and Ultimate only.
     - **Approver**, for merge requests that this user is eligible to approve.
       (For more information, read about [Code Owners](../codeowners/_index.md)). Premium and Ultimate only.
     - **Merged by**, for merge requests merged by this user.
     - **Reviewer**, for merge requests reviewed by this user.
1. Select or type the operator to use for filtering the attribute. The following operators are
   available:
   - `=`: Is
   - `!=`: Is not
1. Enter the text to filter the attribute by.
   You can filter some attributes by **None** or **Any**.
1. Repeat this process to filter by more attributes, joined by a logical
   `AND`.
1. Select a **Sort direction**, either {{< icon name="sort-lowest" >}} for descending order,
   or {{< icon name="sort-highest" >}} for ascending order.

## By environment or deployment date

To filter merge requests by deployment data, such as the environment or a date,
you can type (or select from the dropdown list) the following:

- Environment
- Deployed before
- Deployed after

> [!note]
> Projects that use a [fast-forward merge method](methods/_index.md#fast-forward-merge)
> do not return results, because this method does not create a merge commit.

To filter by an environment, select an option from the dropdown list of available environments.

To filter by `Deployed before` or `Deployed after`, enter a deploy date manually:

- The date refers to when the deployment to an environment (triggered by the
  merge commit) completed successfully.
- Use the format `YYYY-MM-DD`. To specify both a date and time, use double quotes (`"YYYY-MM-DD HH:MM"`).

## Add changes to a merge request

If you have permission to add changes to a merge request, you can do so in several ways. The method to use depends on the complexity of your change, and whether you need access to a development
environment:

- [Edit changes in the Web IDE](../web_ide/_index.md) in your browser. Press <kbd>.</kbd> (period)
  on any project page in GitLab to open the Web IDE. Use this
  browser-based method to edit multiple files, or if you are not comfortable with Git commands.
  You cannot run tests from the Web IDE.
- [Edit changes in Ona](../../../integration/gitpod.md#launch-ona-in-gitlab), if you
  need a full-featured environment to both edit files and run tests afterward. Ona
  supports the GitLab Development Kit (GDK).
  To use Ona, you must turn on Ona in your user account.
- [Push changes from the command line](../../../topics/git/commands.md), if you are
  familiar with Git and the command line.
