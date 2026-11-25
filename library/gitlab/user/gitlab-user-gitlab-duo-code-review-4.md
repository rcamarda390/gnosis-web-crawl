---
title: "GitLab Duo Code Review (non-agentic): Exclude merge requests for a project"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo/code_review
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo Code Review (non-agentic): Exclude merge requests for a project."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-code-review.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-code-review-3.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-code-review-5.md
---

# GitLab Duo Code Review (non-agentic)

> Source: https://docs.gitlab.com/user/gitlab_duo/code_review · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo Code Review (non-agentic): Exclude merge requests for a project.

## Exclude merge requests for a project

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/240236) in GitLab 19.2 as a [beta](https://docs.gitlab.com/policy/development_stages_support.md#beta) [with a flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named duo_code_review_automated_rules. Enabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/245852) in GitLab 19.3. Feature flag duo_code_review_automated_rules removed.

When automatic reviews are turned on for a project,
GitLab Duo reviews every eligible merge request.
To exclude specific merge requests, define exclusion rules in a
.gitlab/duo/mr-review-automated-rules.yaml file.

Exclusion rules only prevent automatic reviews.
You can still request a review manually for any excluded merge request.

To define exclusion rules:

1. In the root of your repository, create a .gitlab/duo directory if one doesn't already exist.
1. In the .gitlab/duo directory, create a file named mr-review-automated-rules.yaml.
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

   - target_branches: Matches the target branch name of the merge request.
   - source_branches: Matches the source branch name of the merge request.
   - authors: Matches the username of the merge request author.

   Patterns support wildcard (glob) matching.
   For example, dependabot/* matches any source branch that starts with dependabot/.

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

## Exclude merge requests for a group

To define exclusion rules for all projects in a group and its subgroups, specify a project to use
as a template.
The template project must contain a .gitlab/duo/mr-review-automated-rules.yaml file.

GitLab Duo combines the exclusion rules from the group template project with the rules defined
in the individual project.
If the same category is defined at both levels, the project's rules take
precedence.
When a group and its subgroups each set a template project, GitLab Duo combines the rules from
every level.

> [!note]
> If you already configured a project to store [custom review instructions](by-subject/gitlab/user/gitlab-user-gitlab-duo-customize-duo-review-instructions.md) for your group, store your mr-review-automated-rules.yaml
> in the same project.
> You can only specify a single project to customize code review for a group, so GitLab automatically
> checks that project for exclusion rules as well. You do not need to follow the steps below again.

Prerequisites:

- The Owner role for the group.
- A project in the group contains the exclusion rules that you want to set.

To configure exclusion rules for a group:

GitLab.com:

For a top-level group:

1. In the top bar, select Search or go to and find your top-level group.
1. In the left sidebar, select Settings > GitLab Duo.
1. Select Change configuration.
1. Under GitLab Duo features > Customize code review, select the project that contains
   the .gitlab/duo/mr-review-automated-rules.yaml file.
1. Select Save changes.

For a group or subgroup:

1. In the top bar, select Search or go to and find your group or subgroup.
1. In the left sidebar, select Settings > General.
1. Expand GitLab Duo features.
1. Under Customize code review, select the project that contains the
   .gitlab/duo/mr-review-automated-rules.yaml file.
1. Select Save changes.

GitLab Self-Managed and GitLab Dedicated:
