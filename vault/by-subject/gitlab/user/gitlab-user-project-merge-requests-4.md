---
title: "Merge requests: Assign a user to a merge request"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/merge_requests
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Merge requests: Assign a user to a merge request."
relates_to: ["gitlab-user-project-merge-requests", "gitlab-user-project-merge-requests-3", "gitlab-user-project-merge-requests-5"]
---

# Merge requests

> Source: https://docs.gitlab.com/user/project/merge_requests · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Merge requests: Assign a user to a merge request.

## Assign a user to a merge request

To assign the merge request to a user, use the `/assign @user` quick action in a text area in
a merge request, or:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Code** > **Merge requests** and find your merge request.
1. In the right sidebar, in the **Assignees** section, select **Edit**.
1. Search for the user you want to assign, and select the user. On GitLab Free, you can assign
   one user per merge request. On GitLab Premium and GitLab Ultimate, you can assign multiple users:

   ![The merge request sidebar displaying multiple assigned users.](img/merge_request_assignees_v16_0.png)

GitLab adds the merge request to the user's **Assigned merge requests** page.

## Participants

Participants are users who interacted with a merge request.
For information about viewing participants, see [participants](../../participants.md).

## Merge a merge request

During the merge request review process, reviewers provide
feedback on your changes. When a reviewer is satisfied with the changes,
they can set the merge request to [auto-merge](auto_merge.md), even if some merge checks are failing.
After all merge checks pass, the merge request is automatically merged, without further action from you.

Default merge permissions:

- The default branch, typically `main`, is protected.
- Only Maintainers and higher roles can merge into the default branch.
- Developers can merge any merge request that targets a non-protected branch.

To determine if you have permission to merge a specific merge request, GitLab checks:

- Your role in the project. For example, Developer, Maintainer, or Owner.
- The branch protections of the target branch.

## Close a merge request

If you decide to permanently stop work on a merge request, close it rather than
[deleting it](manage.md#delete-a-merge-request).

Prerequisites:

- You must be the author or an assignee of the merge request, or
  have the Developer, Maintainer, or Owner role for the project.

To close a merge request in the project:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Code** > **Merge requests** and find your merge request.
1. Scroll to the comment box at the bottom of the page.
1. After the comment box, select **Close merge request**.

GitLab closes the merge request, but preserves records of the merge request,
its comments, and any associated pipelines.

## Delete the source branch

{{< history >}}

- Option to delete the source branch from a closed merge request [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/237646) in GitLab 19.1.

{{< /history >}}

To delete the source branch for a merge request:

- When you create a merge request, by selecting **Delete source branch when merge request accepted**.
- When you merge a merge request, if you have the Maintainer role, by selecting **Delete source branch**.
- When you close a merge request without merging, by selecting **Delete source branch**.

An administrator can make this option the default in the project's settings.
For merge requests from forks, GitLab reads the **Delete source branch** default from the fork, not the target project.

The user who sets auto-merge or merges the merge request performs the branch deletion.
If that user lacks the correct role, such as in a forked project, the source branch deletion fails.
