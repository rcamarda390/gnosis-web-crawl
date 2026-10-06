---
title: "GitLab Duo Code Review (non-agentic): Exclude merge requests for a group"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo/code_review
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Duo Code Review (non-agentic): Exclude merge requests for a group."
relates_to: ["gitlab-user-gitlab-duo-code-review", "gitlab-user-gitlab-duo-code-review-5"]
---

# GitLab Duo Code Review (non-agentic)

> Source: https://docs.gitlab.com/user/gitlab_duo/code_review · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Duo Code Review (non-agentic): Exclude merge requests for a group.

## Exclude merge requests for a group

To define exclusion rules for all projects in a group and its subgroups, specify a project to use
as a template.
The template project must contain a `.gitlab/duo/mr-review-automated-rules.yaml` file.

GitLab Duo combines the exclusion rules from the group template project with the rules defined
in the individual project.
If the same category is defined at both levels, the project's rules take
precedence.
When a group and its subgroups each set a template project, GitLab Duo combines the rules from
every level.

> [!note]
> If you already configured a project to store [custom review instructions](customize_duo/review_instructions.md#configure-custom-review-instructions-for-a-group) for your group, store your `mr-review-automated-rules.yaml`
> in the same project.
> You can only specify a single project to customize code review for a group, so GitLab automatically
> checks that project for exclusion rules as well. You do not need to follow the steps below again.

Prerequisites:

- The Owner role for the group.
- A project in the group contains the exclusion rules that you want to set.

To configure exclusion rules for a group:

{{< tabs >}}

{{< tab title="GitLab.com" >}}

For a top-level group:

1. In the top bar, select **Search or go to** and find your top-level group.
1. In the left sidebar, select **Settings** > **GitLab Duo**.
1. Select **Change configuration**.
1. Under **GitLab Duo features** > **Customize code review**, select the project that contains
   the `.gitlab/duo/mr-review-automated-rules.yaml` file.
1. Select **Save changes**.

For a group or subgroup:

1. In the top bar, select **Search or go to** and find your group or subgroup.
1. In the left sidebar, select **Settings** > **General**.
1. Expand **GitLab Duo features**.
1. Under **Customize code review**, select the project that contains the
   `.gitlab/duo/mr-review-automated-rules.yaml` file.
1. Select **Save changes**.

{{< /tab >}}

{{< tab title="GitLab Self-Managed and GitLab Dedicated" >}}

## Exclude merge requests for a group (cont. 1)

1. In the top bar, select **Search or go to** and find your group or subgroup.
1. In the left sidebar, select **Settings** > **General**.
1. Expand **GitLab Duo features**.
1. Under **Customize code review**, select the project that contains the
   `.gitlab/duo/mr-review-automated-rules.yaml` file.
1. Select **Save changes**.

{{< /tab >}}

{{< /tabs >}}

## Troubleshooting

### Review fails on a large merge request

GitLab Duo Code Review might fail to post a review on merge requests with many large changed files.
Common causes include:

- The combined size of diffs and original file contents exceeds the model's context window.
- The AI Gateway request takes longer than 120 seconds.

For details on the retry and timeout behavior, see
[behavior on large merge requests](#behavior-on-large-merge-requests).

To work around the failure:

- Split the merge request into smaller merge requests.
- [Exclude context](context.md#exclude-context-from-code-review) for files that are not relevant to
  the review.
- Ask a group Owner or instance administrator to select a different model using the **Non-Agentic Code Review** setting.
  See [GitLab.com](model_selection.md#select-a-model-for-a-feature) or
  [GitLab Self-Managed and GitLab Dedicated](../../administration/gitlab_duo/model_selection.md#select-a-model-for-the-instance).

For more information, see [issue 596794](https://gitlab.com/gitlab-org/gitlab/-/work_items/596794).

## Related topics

- [GitLab Duo in merge requests](../project/merge_requests/duo_in_merge_requests.md)
- [Turn on Code Review Flow for GitLab Duo Enterprise seats](../project/merge_requests/duo_in_merge_requests.md#turn-on-code-review-flow-for-gitlab-duo-enterprise-seats).
