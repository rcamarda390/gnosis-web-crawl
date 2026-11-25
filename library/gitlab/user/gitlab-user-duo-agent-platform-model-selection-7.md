---
title: "Agent Platform AI models: Selecting the right model"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/model_selection
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Agent Platform AI models: Selecting the right model."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-model-selection.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-model-selection-6.md
---

# Agent Platform AI models

> Source: https://docs.gitlab.com/user/duo_agent_platform/model_selection · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent Platform AI models: Selecting the right model.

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

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/264445) in GitLab 19.6.

A deprecated model works until GitLab removes it from the feature.
To see when GitLab deprecated or removed a model, see the history of supported models.

When GitLab removes a model from a feature, any group or instance
that selected the model uses the default model of the feature instead.
To use a different model, select it from the dropdown list.

## Troubleshooting

When selecting models other than the default, you might encounter the following issues.

### Model is not available

If you are using the default GitLab model for a GitLab Duo AI-native feature, GitLab might change the default model without notifying the user to maintain optimal performance and reliability.

If GitLab removes a model you selected for a feature, the feature uses its default model.
For more information, see removed models.

### Frontier models are not available during a trial

If you are using a GitLab Duo Agent Platform trial, you cannot use some frontier models because they are not included in trials.

To resolve this, either:

- [Buy GitLab Credits](https://docs.gitlab.com/subscriptions/gitlab_credits.md#buy-gitlab-credits).
- Select another available model.

For more information, see [GitLab Duo Agent Platform trials](https://docs.gitlab.com/subscriptions/free_trials.md#gitlab-duo-agent-platform-trials).

### No default GitLab Duo namespace

When using a GitLab Duo feature with a selected model, you might get an error that indicates that you need to set a default GitLab Duo namespace.

This issue occurs when you belong to multiple GitLab Duo namespaces or work on a project locally
that does not have a GitLab remote configured.

To resolve this, [set a default GitLab Duo namespace](https://docs.gitlab.com/user/profile/preferences.md#set-a-default-gitlab-duo-namespace).

### Model selection for Agentic Chat in IDEs does not work

When selecting a model for Agentic Chat in your IDE, you might find that model
selection does not work.

To resolve this:

1. Check that the connection type for your IDE is set to WebSocket.
1. Ask your network administrator to make sure
   [WebSocket traffic to your GitLab instance is allowed](https://docs.gitlab.com/administration/gitlab_duo/configure/_index.md#allow-inbound-connections-from-clients-to-the-gitlab-instance).
