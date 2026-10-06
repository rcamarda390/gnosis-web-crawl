---
title: "GitLab Duo Code Review (non-agentic): Automatic reviews"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo/code_review
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Duo Code Review (non-agentic): Automatic reviews."
relates_to: ["gitlab-user-gitlab-duo-code-review", "gitlab-user-gitlab-duo-code-review-2", "gitlab-user-gitlab-duo-code-review-4"]
---

# GitLab Duo Code Review (non-agentic)

> Source: https://docs.gitlab.com/user/gitlab_duo/code_review · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Duo Code Review (non-agentic): Automatic reviews.

## Automatic reviews

{{< history >}}

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/issues/506537) automatic reviews for projects to a UI setting in GitLab 18.0.
- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/554070) automatic reviews for groups and instances in GitLab 18.4 as a [beta](../../policy/development_stages_support.md#beta) [with a feature flag](../../administration/feature_flags/_index.md) named `cascading_auto_duo_code_review_settings`. Disabled by default.
- Feature flag `cascading_auto_duo_code_review_settings` [removed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/213240) in GitLab 18.7.

{{< /history >}}

Automatic reviews from GitLab Duo ensure that all merge requests in your project, group, or instance
receive an initial review.

When a user creates a merge request, GitLab Duo automatically reviews it unless:

- It's marked as draft. For GitLab Duo to review the merge request, mark it ready.
- It contains no changes. For GitLab Duo to review the merge request, add changes to it.
- It matches one or more exclusion rules you set. For GitLab Duo to review the merge request,
  manually request a review.

{{< tabs >}}

{{< tab title="Project" >}}

Prerequisites:

- The Maintainer or Owner role for the project.

To turn on automatic reviews for a project:

1. In the top bar, select **Search or go to** and find your project.
1. In the left sidebar, select **Settings** > **Merge requests**.
1. In the **GitLab Duo Code Review** section, select **Enable automatic reviews by GitLab Duo**.
1. Select **Save changes**.

{{< /tab >}}

{{< tab title="Group" >}}

Prerequisites:

- The Owner role for the group.

To turn on automatic reviews for a group:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Settings** > **General**.
1. Expand the **Merge requests** section.
1. In the **GitLab Duo Code Review** section, select **Enable automatic reviews by GitLab Duo**.
1. Select **Save changes**.

## Automatic reviews (cont. 1)

Settings cascade from group to project. More specific settings override broader ones.

{{< /tab >}}

{{< tab title="Instance" >}}

Prerequisites:

- Administrator access

To turn on automatic reviews for an instance:

1. In the upper-right corner, select **Admin**.
1. In the left sidebar, select **Settings** > **General**.
1. In the **GitLab Duo Code Review** section, select **Enable automatic reviews by GitLab Duo**.
1. Select **Save changes**.

Settings cascade from instance to group to project. More specific settings override broader ones.

{{< /tab >}}

{{< /tabs >}}

After you enable automatic reviews, you can specify rules to exclude specific merge requests.
