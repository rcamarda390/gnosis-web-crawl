---
title: "Get started managing code: Step 4: Have the code reviewed"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/get_started/get_started_managing_code
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Get started managing code: Step 4: Have the code reviewed."
relates_to:
  - by-subject/gitlab/user/gitlab-user-get-started-get-started-managing-code.md
---

# Get started managing code

> Source: https://docs.gitlab.com/user/get_started/get_started_managing_code · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Get started managing code: Step 4: Have the code reviewed.

## Step 4: Have the code reviewed

After you create a merge request that proposes changes to the codebase,
you can have your proposal reviewed.
Code reviews help maintain code quality and consistency.
It's also an opportunity for knowledge sharing among team members.

The merge request shows the difference between the proposed changes
and the branch you want to merge into.

Reviewers can see the changes and leave comments on specific lines of code.
Reviewers can also suggest changes directly in the diff.

Reviewers can approve the changes or request additional changes before merging.
GitLab tracks the review status and prevents merging until necessary approvals are obtained.

Your organization might have protection rules that require specific approvals
or prevent certain actions. For example, you might need approval from a code owner
for files you're changing, or your merge request might need a certain number of approvals
before it can be merged.

For more information, see:

- [Request a review of your merge request](https://docs.gitlab.com/user/project/merge_requests/reviews/_index.md#request-a-review)
- [Add suggestions to a merge request](https://docs.gitlab.com/user/project/merge_requests/reviews/suggestions.md#create-suggestions)
- [Merge request approvals](https://docs.gitlab.com/user/project/merge_requests/approvals/_index.md)
- [Code Owners](https://docs.gitlab.com/user/project/codeowners/_index.md)

## Step 5: Merge the merge request

Before your changes can be merged, the merge request usually needs to be approved by other people,
and to have a passing CI/CD pipeline. The requirements are custom to your organization, but
usually they include ensuring:

- The code changes adhere to your organization's guidelines.
- The commit messages are clear, and link to related issues.

Protected branches and other repository protection measures might prevent you from
merging directly or require additional steps. If you can't merge your changes,
check with your team about the protection rules in place.

Merge conflicts can occur if someone else edits a file after you created your branch,
but before you merged it into the target branch. You must resolve any conflicts before you can merge.

For more information, see:

- [Merge conflicts](https://docs.gitlab.com/user/project/merge_requests/conflicts.md)
- [Merge methods](https://docs.gitlab.com/user/project/merge_requests/methods/_index.md)
- [Protect your repository](https://docs.gitlab.com/user/project/repository/protect.md)
