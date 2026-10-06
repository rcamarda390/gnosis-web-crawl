---
title: "Agent Platform AI models: Select a model for Agentic Chat"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/model_selection
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Agent Platform AI models: Select a model for Agentic Chat."
relates_to: ["gitlab-user-duo-agent-platform-model-selection", "gitlab-user-duo-agent-platform-model-selection-5", "gitlab-user-duo-agent-platform-model-selection-7"]
---

# Agent Platform AI models

> Source: https://docs.gitlab.com/user/duo_agent_platform/model_selection · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Agent Platform AI models: Select a model for Agentic Chat.

## Select a model for Agentic Chat

{{< history >}}

- Restricting Agentic Chat to specific models [introduced](https://gitlab.com/groups/gitlab-org/-/work_items/22028) in GitLab 19.1 [with a feature flag](../../administration/feature_flags/_index.md) named `model_selection_allowlist`. Enabled by default.
- Restricting Agentic Chat to specific models [generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/600369) in GitLab 19.2. Feature flag `model_selection_allowlist` removed.

{{< /history >}}

To select a model for Agentic Chat:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Settings** > **GitLab Duo**.
1. Under **Model selection**, select **Manage models**.
1. Go to the **GitLab Duo Agentic Chat** section.
1. From the **Default model** dropdown list, select a model.
   This model is pinned by default and cannot be changed
   by users unless you selected the GitLab default model.
   In that case, all GitLab-managed models are available to users.
1. Optional. To restrict Agentic Chat to specific models:

   1. Under the **Default model** dropdown list, select **Configure**.
   1. In the **Available models: Agentic Chat** dialog, select the
      **Restrict to specific models** checkbox.
   1. Select the models you want Agentic Chat to use.
      To select every model, select the **Select all models** checkbox.
      To clear all selected models, select **Clear all models**.

      > [!note]
      > The default model is always available to users and cannot be cleared.
      > To save your changes, you must select at least one model in addition to the default model.

   1. Select **Save**.

   > [!note]
   > To restrict Agentic Chat to specific models, you must select a GitLab-managed
   > model as the default model.

## Select a model for other agentic features

To select a model for other agentic features:

1. In the top bar, select **Search or go to** and find your group.
1. In the left sidebar, select **Settings** > **GitLab Duo**.
1. Under **Model selection**, select **Manage models**.
1. Find the feature you want to configure under **GitLab Duo Agent Platform**.
1. Select a model from the dropdown list to set as the default model.
1. Optional. To apply a model to multiple features in a section, from the **Bulk update** dropdown list, select a model.
   The model applies only to the features it is compatible with.
1. Optional. To switch all features in a section back to their default models, select **Reset to default**.

To specify a model for the GitLab Duo CLI, see [select a model](../gitlab_duo_cli/use.md#select-a-model).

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
