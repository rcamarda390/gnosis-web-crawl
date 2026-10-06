---
title: "GitLab Duo Code Review (non-agentic): Start a new review on push"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo/code_review
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Duo Code Review (non-agentic): Start a new review on push."
relates_to: ["gitlab-user-gitlab-duo-code-review", "gitlab-user-gitlab-duo-code-review-3", "gitlab-user-gitlab-duo-code-review-5"]
---

# GitLab Duo Code Review (non-agentic)

> Source: https://docs.gitlab.com/user/gitlab_duo/code_review · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Duo Code Review (non-agentic): Start a new review on push.

## Start a new review on push

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/254523) in GitLab 19.5.

{{< /history >}}

GitLab Duo starts a new review when a user pushes to the source branch of a merge request and all of
the following are true:

- Automatic reviews are turned on for the project.
- The merge request is open and not a draft.
- GitLab Duo is already a reviewer on the merge request.
- The push changes the diff.

A push that does not change the diff, such as a rebase with no content change, does not start a new
review.
If a GitLab Duo review is in progress when the push occurs, GitLab stops that review and starts a
new one.

You can turn off automatic reviews after pushes for a project, group, or instance.

{{< tabs >}}

{{< tab title="Project" >}}

Prerequisites:

- The Maintainer or Owner role for the project.
- Automatic reviews are turned on.

To change this setting for a project:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Settings** > **Merge requests**.
1. In the **GitLab Duo Code Review** section, select or clear **Start a new review on push**.
1. Select **Save changes**.

{{< /tab >}}

{{< tab title="Group" >}}

Prerequisites:

- The Owner role for the group.
- Automatic reviews are turned on.

To change this setting for a group:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Settings** > **General**.
1. Expand the **Merge requests** section.
1. In the **GitLab Duo Code Review** section, select or clear **Start a new review on push**.
1. Select **Save changes**.

Settings cascade from group to project. More specific settings override broader ones.

{{< /tab >}}

{{< tab title="Instance" >}}

Prerequisites:

- Administrator access.
- Automatic reviews are turned on.

To change this setting for an instance:

## Start a new review on push (cont. 1)

1. In the upper-right corner, select **Admin**.
1. In the left sidebar, select **Settings** > **General**.
1. In the **GitLab Duo Code Review** section, select or clear **Start a new review on push**.
1. Select **Save changes**.

Settings cascade from instance to group to project. More specific settings override broader ones.

{{< /tab >}}

{{< /tabs >}}
