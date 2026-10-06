---
title: "Customize review instructions for GitLab Duo: Configure custom review instructions for a group"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo/customize_duo/review_instructions
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Customize review instructions for GitLab Duo: Configure custom review instructions for a group."
relates_to: ["gitlab-user-gitlab-duo-customize-duo-review-instructions", "gitlab-user-gitlab-duo-customize-duo-review-instructions-2", "gitlab-user-gitlab-duo-customize-duo-review-instructions-4"]
---

# Customize review instructions for GitLab Duo

> Source: https://docs.gitlab.com/user/gitlab_duo/customize_duo/review_instructions · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Customize review instructions for GitLab Duo: Configure custom review instructions for a group.

## Configure custom review instructions for a group

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/230090) in GitLab 19.0.

{{< /history >}}

You can define custom review instructions for a group by specifying a project to use as a template.
The template project must contain a `.gitlab/duo/mr-review-instructions.yaml` file with review
instructions that apply to all projects in the group and its subgroups.

When GitLab Duo performs a code review, it combines instructions from the top-level group with instructions defined in the individual project.

> [!note]
> If you already configured a project to store [automatic review exclusion rules](../code_review.md#exclude-merge-requests-for-a-group)
> for your group, store your `mr-review-instructions.yaml` in the same project.
> You can only specify a single project to customize code review for a group, so GitLab automatically
> checks that project for review instructions as well. You do not need to follow the steps below again.

Prerequisites:

- The Owner role for the top-level group.
- A project in the group contains the custom review instructions that you want to use as a template.

  > [!warning]
  > Do not store sensitive or confidential information in `mr-review-instructions.yaml`.
  > Any user who can view a merge request in the group can access group review instructions,
  > even if they do not have access to the project that contains the file.

To configure custom review instructions for a group:

{{< tabs >}}

{{< tab title="GitLab.com" >}}

1. In the top bar, select **Search or go to** and find your top-level group.
1. In the left sidebar, select **Settings** > **GitLab Duo**.
1. Select **Change configuration**.
1. Under **GitLab Duo features** > **Customize code review**, select the project that contains
   the `.gitlab/duo/mr-review-instructions.yaml` file with your group's review instructions.
1. Select **Save changes**.

{{< /tab >}}

{{< tab title="GitLab Self-Managed and GitLab Dedicated" >}}

## Configure custom review instructions for a group (cont. 1)

1. In the top bar, select **Search or go to** and find your top-level group.
1. In the left sidebar, select **Settings** > **General**.
1. Expand **GitLab Duo features**.
1. Under **Customize code review**, select the project that contains the
   `.gitlab/duo/mr-review-instructions.yaml` file with your group's review instructions.
1. Select **Save changes**.

{{< /tab >}}

{{< /tabs >}}

## Configure custom review instructions for an instance

{{< details >}}

- Offering: GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/237573) in GitLab 19.1.

{{< /history >}}

On GitLab Self-Managed and GitLab Dedicated, you can define instance-wide custom review instructions
by specifying a project to use as a template.
The template project must contain a `.gitlab/duo/mr-review-instructions.yaml` file with review
instructions that apply to every project on the instance.

When GitLab Duo performs a code review, it combines instance instructions with the group and
project instructions.

Prerequisites:

- Administrator access for the instance.
- A project on the instance contains the custom review instructions that you want to use as a template.

  > [!warning]
  > Do not store sensitive or confidential information in `mr-review-instructions.yaml`.
  > Any user who can view a merge request on the instance can access instance review instructions,
  > even if they do not have access to the project that contains the file.

To configure custom review instructions for an instance:

1. In the upper-right corner, select **Admin**.
1. In the left sidebar, select **GitLab Duo**.
1. Select **Change configuration**.
1. Under **Customize code review**, select the project that
   contains the `.gitlab/duo/mr-review-instructions.yaml` file with your review instructions.
1. Select **Save changes**.
