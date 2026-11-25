---
title: "GitLab Duo Code Review (non-agentic): Contextual awareness"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo/code_review
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo Code Review (non-agentic): Contextual awareness."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-code-review.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-code-review-3.md
---

# GitLab Duo Code Review (non-agentic)

> Source: https://docs.gitlab.com/user/gitlab_duo/code_review · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo Code Review (non-agentic): Contextual awareness.

## Contextual awareness

When you use GitLab Duo Code Review, the following data is sent to the large language model:

- Merge request title
- Merge request description
- File contents before changes applied (for context)
- Merge request diffs
- Filenames
- Custom instructions

To specify content to exclude, see [exclude context from Code Review](by-subject/gitlab/user/gitlab-user-gitlab-duo-context.md).

#### Behavior on large merge requests

GitLab Duo Code Review sends the merge request diffs and the original contents of changed files
to the model. The combined prompt is subject to the [selected model's](by-subject/gitlab/user/gitlab-user-gitlab-duo-model-selection.md) context window.

For large merge requests, GitLab Duo Code Review uses a fallback to improve the chance of a
successful review:

1. The initial request includes the merge request diffs and the original file contents.
1. If that request fails, GitLab Duo Code Review automatically retries without the original file
   contents.
1. If the retry also fails, GitLab Duo Code Review returns a generic error message.

The retry without file contents reduces prompt size, but also reduces the context the model has when
reviewing your changes. Comments might be less specific than a review that includes the original
file contents.

GitLab Duo Code Review uses the instance
[AI Gateway request timeout](https://docs.gitlab.com/administration/gitlab_duo_self_hosted/configure_duo_features.md#configure-timeout-for-the-ai-gateway).
Reviews that do not complete in this window also surface as generic errors.

To reduce the risk of failed reviews on large merge requests:

## Contextual awareness (cont. 1)

- Split large merge requests into smaller ones.
- [Exclude context](by-subject/gitlab/user/gitlab-user-gitlab-duo-context.md) for files that are not relevant to
  the review.
- Ask a group Owner or instance administrator to select a different model using the Non-Agentic Code Review setting.
  See [GitLab.com](by-subject/gitlab/user/gitlab-user-gitlab-duo-model-selection.md) or
  [GitLab Self-Managed and GitLab Dedicated](https://docs.gitlab.com/administration/gitlab_duo/model_selection.md#select-a-model-for-the-instance).

## Interact with GitLab Duo in reviews

You can mention @GitLabDuo in comments to interact with GitLab Duo on your merge request. You can
ask follow-up questions on its review comments, or ask questions on any discussion thread in your
merge request.

Interactions with GitLab Duo can help to improve the suggestions and feedback as you work to improve
your merge request.

Feedback provided to GitLab Duo does not influence later reviews of other merge requests.
There is a feature request to add this functionality, see [issue 560116](https://gitlab.com/gitlab-org/gitlab/-/issues/560116).

## Custom code review instructions

You can create custom MR review instructions to ensure consistent and specific
code review standards in your project.

For more information, see [customize review instructions for GitLab Duo](by-subject/gitlab/user/gitlab-user-gitlab-duo-customize-duo-review-instructions.md).
