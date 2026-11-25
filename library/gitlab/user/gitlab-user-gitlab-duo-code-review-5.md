---
title: "GitLab Duo Code Review (non-agentic): Exclude merge requests for a group (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo/code_review
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo Code Review (non-agentic): Exclude merge requests for a group (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-code-review.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-code-review-4.md
---

# GitLab Duo Code Review (non-agentic)

> Source: https://docs.gitlab.com/user/gitlab_duo/code_review · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo Code Review (non-agentic): Exclude merge requests for a group (cont. 1).

## Exclude merge requests for a group (cont. 1)

1. In the top bar, select Search or go to and find your group or subgroup.
1. In the left sidebar, select Settings > General.
1. Expand GitLab Duo features.
1. Under Customize code review, select the project that contains the
   .gitlab/duo/mr-review-automated-rules.yaml file.
1. Select Save changes.

## Troubleshooting

### Review fails on a large merge request

GitLab Duo Code Review might fail to post a review on merge requests with many large changed files.
Common causes include:

- The combined size of diffs and original file contents exceeds the model's context window.
- The AI Gateway request takes longer than 120 seconds.

For details on the retry and timeout behavior, see
behavior on large merge requests.

To work around the failure:

- Split the merge request into smaller merge requests.
- [Exclude context](by-subject/gitlab/user/gitlab-user-gitlab-duo-context.md) for files that are not relevant to
  the review.
- Ask a group Owner or instance administrator to select a different model using the Non-Agentic Code Review setting.
  See [GitLab.com](by-subject/gitlab/user/gitlab-user-gitlab-duo-model-selection.md) or
  [GitLab Self-Managed and GitLab Dedicated](https://docs.gitlab.com/administration/gitlab_duo/model_selection.md#select-a-model-for-the-instance).

For more information, see [issue 596794](https://gitlab.com/gitlab-org/gitlab/-/work_items/596794).

## Related topics

- [GitLab Duo in merge requests](https://docs.gitlab.com/user/project/merge_requests/duo_in_merge_requests.md)
- [Turn on Code Review Flow for GitLab Duo Enterprise seats](https://docs.gitlab.com/user/project/merge_requests/duo_in_merge_requests.md#turn-on-code-review-flow-for-gitlab-duo-enterprise-seats).
