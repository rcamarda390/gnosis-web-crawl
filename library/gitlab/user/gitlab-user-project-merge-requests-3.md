---
title: "Merge requests: By environment or deployment date"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/merge_requests
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Merge requests: By environment or deployment date."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-merge-requests.md
  - by-subject/gitlab/user/gitlab-user-project-merge-requests-2.md
  - by-subject/gitlab/user/gitlab-user-project-merge-requests-4.md
---

# Merge requests

> Source: https://docs.gitlab.com/user/project/merge_requests · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Merge requests: By environment or deployment date.

## By environment or deployment date

To filter merge requests by deployment data, such as the environment or a date,
you can type (or select from the dropdown list) the following:

- Environment
- Deployed before
- Deployed after

> [!note]
> Projects that use a [fast-forward merge method](https://docs.gitlab.com/user/project/methods/_index.md#fast-forward-merge)
> do not return results, because this method does not create a merge commit.

To filter by an environment, select an option from the dropdown list of available environments.

To filter by Deployed before or Deployed after, enter a deploy date manually:

- The date refers to when the deployment to an environment (triggered by the
  merge commit) completed successfully.
- Use the format YYYY-MM-DD. To specify both a date and time, use double quotes ("YYYY-MM-DD HH:MM").

## Add changes to a merge request

If you have permission to add changes to a merge request, you can do so in several ways. The method to use depends on the complexity of your change, and whether you need access to a development
environment:

- [Edit changes in the Web IDE](https://docs.gitlab.com/user/web_ide/_index.md) in your browser. Press <kbd>.</kbd> (period)
  on any project page in GitLab to open the Web IDE. Use this
  browser-based method to edit multiple files, or if you are not comfortable with Git commands.
  You cannot run tests from the Web IDE.
- [Edit changes in Ona](https://docs.gitlab.com/integration/gitpod.md#launch-ona-in-gitlab), if you
  need a full-featured environment to both edit files and run tests afterward. Ona
  supports the GitLab Development Kit (GDK).
  To use Ona, you must turn on Ona in your user account.
- [Push changes from the command line](https://docs.gitlab.com/topics/git/commands.md), if you are
  familiar with Git and the command line.

## Assign a user to a merge request

To assign the merge request to a user, use the /assign @user quick action in a text area in
a merge request, or:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Code > Merge requests and find your merge request.
1. In the right sidebar, in the Assignees section, select Edit.
1. Search for the user you want to assign, and select the user. On GitLab Free, you can assign
   one user per merge request. On GitLab Premium and GitLab Ultimate, you can assign multiple users:

The merge request sidebar displaying multiple assigned users.

GitLab adds the merge request to the user's Assigned merge requests page.

## Participants

Participants are users who interacted with a merge request.
For information about viewing participants, see [participants](https://docs.gitlab.com/participants.md).

## Merge a merge request

During the merge request review process, reviewers provide
feedback on your changes. When a reviewer is satisfied with the changes,
they can set the merge request to [auto-merge](https://docs.gitlab.com/user/project/auto_merge.md), even if some merge checks are failing.
After all merge checks pass, the merge request is automatically merged, without further action from you.

Default merge permissions:

- The default branch, typically main, is protected.
- Only Maintainers and higher roles can merge into the default branch.
- Developers can merge any merge request that targets a non-protected branch.

To determine if you have permission to merge a specific merge request, GitLab checks:

- Your role in the project. For example, Developer, Maintainer, or Owner.
- The branch protections of the target branch.

## Close a merge request

If you decide to permanently stop work on a merge request, close it rather than
[deleting it](https://docs.gitlab.com/user/project/manage.md#delete-a-merge-request).

Prerequisites:

- You must be the author or an assignee of the merge request, or
  have the Developer, Maintainer, or Owner role for the project.

To close a merge request in the project:

1. In the top bar, select Search or go to and find your project.
1. In the left sidebar, select Code > Merge requests and find your merge request.
1. Scroll to the comment box at the bottom of the page.
1. After the comment box, select Close merge request.

GitLab closes the merge request, but preserves records of the merge request,
its comments, and any associated pipelines.
