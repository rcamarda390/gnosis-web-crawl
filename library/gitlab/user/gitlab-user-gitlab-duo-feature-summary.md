---
title: "GitLab Duo Non-Agentic features"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo/feature_summary
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Duo Non-Agentic features."
relates_to:
---

# GitLab Duo Non-Agentic features

> Source: https://docs.gitlab.com/user/gitlab_duo/feature_summary · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo Non-Agentic features.

- Tier: Premium, Ultimate
- Add-on: GitLab Duo Pro or Enterprise
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

The following features are generally available on GitLab.com, GitLab Self-Managed, and GitLab Dedicated.
They require a Premium or Ultimate subscription and one of the available add-ons.

The GitLab Duo with Amazon Q features are available as a separate add-on, and
are available on GitLab Self-Managed only.

| Feature | GitLab Duo Pro | GitLab Duo Enterprise | GitLab Duo with Amazon Q |
|---------|----------------|----------------------|--------------------------|
| [Code Suggestions](by-subject/gitlab/user/gitlab-user-project-repository-code-suggestions.md)[^code-suggestions-available] | Yes | Yes | Yes |
| [GitLab Duo Non-Agentic Chat](by-subject/gitlab/user/gitlab-user-gitlab-duo-chat.md) | Yes | Yes | Yes |
| [Code Explanation](https://docs.gitlab.com/user/gitlab_duo_chat/examples.md#explain-selected-code) in IDEs | Yes | Yes | Yes |
| [Refactor Code](https://docs.gitlab.com/user/gitlab_duo_chat/examples.md#refactor-code-in-the-ide) in IDEs | Yes | Yes | Yes |
| [Fix Code](https://docs.gitlab.com/user/gitlab_duo_chat/examples.md#fix-code-in-the-ide) in IDEs | Yes | Yes | Yes |
| [Test Generation](https://docs.gitlab.com/user/gitlab_duo_chat/examples.md#write-tests-in-the-ide) in IDEs | Yes | Yes | Yes |
| [Code Explanation](https://docs.gitlab.com/user/project/repository/code_explain.md) in GitLab UI | Yes | Yes | Yes |
| [Discussion Summary](by-subject/gitlab/user/gitlab-user-discussions.md) | No | Yes | Yes |
| [Code Review](by-subject/gitlab/user/gitlab-user-gitlab-duo-code-review.md)[^amazon-supports-different] | No | Yes | Yes |
| [Root Cause Analysis](https://docs.gitlab.com/user/gitlab_duo_chat/examples.md#troubleshoot-failed-cicd-jobs-with-root-cause-analysis) | No | Yes | Yes |
| [Vulnerability Explanation](https://docs.gitlab.com/user/application_security/analyze/duo.md) | No | Yes | Yes |
| [Vulnerability Resolution](https://docs.gitlab.com/user/application_security/remediate/duo.md) | No | Yes | Yes |
| [Merge Commit Message Generation](https://docs.gitlab.com/user/project/merge_requests/duo_in_merge_requests.md#generate-a-merge-commit-message) | No | Yes | Yes |

## GitLab Duo Non-Agentic features (continued 1)

[^code-suggestions-available]: Code Suggestions is also available as part of the GitLab Duo Agent Platform, without an
    additional add-on.
[^amazon-supports-different]: Amazon Q supports a different version of this feature.
    [View how to use Amazon Q to review code](by-subject/gitlab/user/gitlab-user-duo-amazon-q.md).

## Beta and experimental features

The following features are not yet generally available.

They require a Premium or Ultimate subscription and the GitLab Duo Enterprise add-on.

| Feature | GitLab Duo Pro | GitLab Duo Enterprise | GitLab Duo with Amazon Q |
|---------|----------------|----------------------|--------------------------|
| [Merge Request Summary](https://docs.gitlab.com/user/project/merge_requests/duo_in_merge_requests.md#generate-a-description-by-summarizing-code-changes) | No | Yes | No |
| [Code Review Summary](https://docs.gitlab.com/user/project/merge_requests/duo_in_merge_requests.md#summarize-a-code-review) | No | Yes | No |
| [Issue Description Generation](https://docs.gitlab.com/user/project/issues/managing_issues.md#populate-an-issue-with-issue-description-generation) | No | Yes | No |

## Features available in GitLab Duo Self-Hosted

Your organization can self-host your language models.

To learn which GitLab Duo features are available with GitLab Duo Self-Hosted,
see the
[supported features list](https://docs.gitlab.com/administration/gitlab_duo_self_hosted/_index.md#feature-versions-and-status).

## Amazon Q Developer Pro included with GitLab Duo With Amazon Q

License credits for [Amazon Q Developer Pro](https://aws.amazon.com/q/developer/) are included
with a subscription to GitLab Duo with Amazon Q.

This subscription includes access to agentic chat and command-line tools, including:

- [Amazon Q Developer in the IDE](https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/q-in-IDE.html), including Visual Studio, VS Code, JetBrains, and Eclipse.
- [Amazon Q Developer on the command line](https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/command-line.html).
- [Amazon Q Developer in the AWS Management Console](https://aws.amazon.com/q/developer/operate/).

For more information about the capabilities of Amazon Q Developer, see the [AWS website](https://aws.amazon.com/q/developer/).
