---
title: "GitLab Duo Code Review (non-agentic): Exclude merge requests for a project"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo/code_review
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Duo Code Review (non-agentic): Exclude merge requests for a project."
relates_to: ["gitlab-user-gitlab-duo-code-review", "gitlab-user-gitlab-duo-code-review-4", "gitlab-user-gitlab-duo-code-review-6"]
---

# GitLab Duo Code Review (non-agentic)

> Source: https://docs.gitlab.com/user/gitlab_duo/code_review · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Duo Code Review (non-agentic): Exclude merge requests for a project.

## Exclude merge requests for a project

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/240236) in GitLab 19.2 as a [beta](../../policy/development_stages_support.md#beta) [with a flag](../../administration/feature_flags/_index.md) named `duo_code_review_automated_rules`. Enabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/245852) in GitLab 19.3. Feature flag `duo_code_review_automated_rules` removed.

{{< /history >}}

When automatic reviews are turned on for a project,
GitLab Duo reviews every eligible merge request.
To exclude specific merge requests, define exclusion rules in a
`.gitlab/duo/mr-review-automated-rules.yaml` file.

Exclusion rules only prevent automatic reviews.
You can still request a review manually for any excluded merge request.

To define exclusion rules:

1. In the root of your repository, create a `.gitlab/duo` directory if one doesn't already exist.
1. In the `.gitlab/duo` directory, create a file named `mr-review-automated-rules.yaml`.
1. Add exclusion rules using the following format:

   ```yaml
   exclude:
     target_branches:
       - <pattern>
     source_branches:
       - <pattern>
     authors:
       - <pattern>
   ```

   Each key is optional.
   GitLab Duo skips the automatic review when a merge request matches any pattern in any category:

   - `target_branches`: Matches the target branch name of the merge request.
   - `source_branches`: Matches the source branch name of the merge request.
   - `authors`: Matches the username of the merge request author.

   Patterns support wildcard (glob) matching.
   For example, `dependabot/*` matches any source branch that starts with `dependabot/`.

   For example, to skip automatic reviews for merge requests that target a release branch or
   that a bot account creates:

   ```yaml
   exclude:
     target_branches:
       - "release/*"
     authors:
       - "*-bot"
   ```

1. Commit the file to the default branch of your repository.

## Exclude merge requests for a project (cont. 1)

GitLab Duo reads the exclusion rules from the default branch of your repository.
GitLab Duo does not apply rules on other branches.
