---
title: "GitLab Duo AI models: GitLab Duo for merge requests"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo/model_selection
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo AI models: GitLab Duo for merge requests."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-model-selection.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-model-selection-3.md
---

# GitLab Duo AI models

> Source: https://docs.gitlab.com/user/gitlab_duo/model_selection · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo AI models: GitLab Duo for merge requests.

## GitLab Duo for merge requests

| Model | Merge Commit Message Generation | Merge Request Summary | Code Review Summary | Non-Agentic Code Review |
|------------|--------------------------------|------------------------|---------------------|-------------|
| Claude Sonnet 4.5 Bedrock | No | No | No | Yes |
| Claude Sonnet 4.6 | No | No | No | Yes |
| Claude Sonnet 4.6 Gemini Enterprise Agent Platform | No | No | No | Yes |

## Other GitLab Duo features

| Model | Vulnerability Explanation | Vulnerability Resolution | GitLab Duo for CLI | Discussion Summary |
|------------|----------------------------|--------------------------|-------------------|---------------------|
| Claude Haiku 4.5 | No | | Yes | No |
| Claude Sonnet 4.6 | Yes | Yes | Yes | Yes |
| Claude Sonnet 4.6 Gemini Enterprise Agent Platform | Yes | | | Yes |

## Select a model for a feature

- Offering: GitLab.com

- [Introduced](https://gitlab.com/groups/gitlab-org/-/work_items/17570) for top-level groups in GitLab 18.1 with a [flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named ai_model_switching. Disabled by default.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/issues/526307) to beta in GitLab 18.4.
- [Enabled](https://gitlab.com/gitlab-org/gitlab/-/issues/526307) in GitLab 18.4.
- [Generally available](https://gitlab.com/groups/gitlab-org/-/work_items/18818) in GitLab 18.5. Feature flag ai_model_switching enabled.
- Feature flag ai_model_switching [removed](https://gitlab.com/gitlab-org/gitlab/-/issues/526307) in GitLab 18.7.

You can select a model for a feature in a top-level group. The model that you select
applies to that feature for all child groups and projects.

To set a model for an instance on GitLab Self-Managed or GitLab Dedicated, see
[model selection](https://docs.gitlab.com/administration/gitlab_duo/model_selection.md).

Prerequisites:

- You have the Owner role for the group.
- The group that you select models for is a top-level group.
- In GitLab 18.3 or later, if you belong to multiple GitLab Duo namespaces, you must [assign a default namespace](https://docs.gitlab.com/user/profile/preferences.md#set-a-default-gitlab-duo-namespace).

To select a model for a feature:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Settings > GitLab Duo.
1. Under Model selection, select Manage models.
1. Find the feature you want to configure and select a model from the dropdown list.
1. Optional. To apply a model to multiple features in a section, from the Bulk update dropdown list, select a model.
   The model applies only to the features it is compatible with.
1. Optional. To switch all features in a section back to their default models, select Reset to default.

## Selecting the right model

For many use cases, starting with a faster, more cost-effective model like
Claude Haiku 4.5 or GPT-5.4 Mini can be the optimal approach.
For this approach:

1. Select Claude Haiku 4.5 or GPT-5.4 Mini.
1. Test your use case thoroughly.
1. Evaluate if performance meets your requirements.
1. Upgrade only if necessary for specific capability gaps.

You can use this approach for the following:

- Exploratory or high-volume tasks
- Applications with strict latency requirements
- Cost-sensitive implementations

## Removed models

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/271376) in GitLab 19.7.

A deprecated model works until GitLab removes it from the feature.
To see when GitLab deprecated or removed a model, see the history of supported models.

When GitLab removes a model from a feature, any group or instance
that selected the model uses the default model of the feature instead.
To use a different model, select it from the dropdown list.

For Code Suggestions, GitLab might use a replacement model instead of the default model.
