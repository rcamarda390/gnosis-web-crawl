---
title: "Agent Platform AI models: Select a model for Agentic Chat"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/model_selection
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Agent Platform AI models: Select a model for Agentic Chat."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-model-selection.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-model-selection-5.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-model-selection-7.md
---

# Agent Platform AI models

> Source: https://docs.gitlab.com/user/duo_agent_platform/model_selection · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent Platform AI models: Select a model for Agentic Chat.

## Select a model for Agentic Chat

- Restricting Agentic Chat to specific models [introduced](https://gitlab.com/groups/gitlab-org/-/work_items/22028) in GitLab 19.1 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named model_selection_allowlist. Enabled by default.
- Restricting Agentic Chat to specific models [generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/600369) in GitLab 19.2. Feature flag model_selection_allowlist removed.
- Restricting Agentic Chat to specific models [extended](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/259163) to external agents and third-party tools in GitLab 19.5 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named third_party_agent_token_model_allowlist. Disabled by default.
- Restricting Agentic Chat to specific models for external agents and third-party tools [generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/632588) in GitLab 19.6. Feature flag third_party_agent_token_model_allowlist removed.

To select a model for Agentic Chat:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Settings > GitLab Duo.
1. Under Model selection, select Manage models.
1. Go to the GitLab Duo Agentic Chat section.
1. From the Default model dropdown list, select a model.
   This model is pinned by default and cannot be changed
   by users unless you selected the GitLab default model.
   In that case, all GitLab-managed models are available to users.
1. Optional. To restrict Agentic Chat to specific models:

   1. Under the Default model dropdown list, select Configure.
   1. In the Available models: Agentic Chat dialog, select the
      Restrict to specific models checkbox.
   1. Select the models you want Agentic Chat to use.
      To select every model, select the Select all models checkbox.
      To clear all selected models, select Clear all models.

## Select a model for Agentic Chat (cont. 1)

      > [!note]
      > The default model is always available to users and cannot be cleared.
      > To save your changes, you must select at least one model in addition to the default model.

   1. Select Save.

   > [!note]
   > To restrict Agentic Chat to specific models, you must select a GitLab-managed
   > model as the default model.

The restriction also applies to [external agents](https://docs.gitlab.com/user/duo_agent_platform/agents/external.md)
that use GitLab-managed credentials.
It also applies to third-party tools, such as OpenCode, that use a GitLab AI Gateway token.
If one of these agents or tools requests a model that is not in the list, the request fails with an HTTP 403 error.
Add the models that these agents use to the list.
Some agents use more than one model.
For example, Claude Code also uses a smaller model for background tasks.

> [!note]
> A change to the list applies to new tokens.
> Existing tokens can stay valid for up to one hour.

## Select a model for other agentic features

To select a model for other agentic features:

1. In the top bar, select Search or go to and find your group.
1. In the left sidebar, select Settings > GitLab Duo.
1. Under Model selection, select Manage models.
1. Find the feature you want to configure under GitLab Duo Agent Platform.
1. Select a model from the dropdown list to set as the default model.
1. Optional. To apply a model to multiple features in a section, from the Bulk update dropdown list, select a model.
   The model applies only to the features it is compatible with.
1. Optional. To switch all features in a section back to their default models, select Reset to default.

To specify a model for the GitLab Duo CLI, see [select a model](by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-use.md).
