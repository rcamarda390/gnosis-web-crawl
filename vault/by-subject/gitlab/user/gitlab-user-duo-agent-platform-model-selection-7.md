---
title: "Agent Platform AI models: Troubleshooting"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/model_selection
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Agent Platform AI models: Troubleshooting."
relates_to: ["gitlab-user-duo-agent-platform-model-selection", "gitlab-user-duo-agent-platform-model-selection-6"]
---

# Agent Platform AI models

> Source: https://docs.gitlab.com/user/duo_agent_platform/model_selection · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Agent Platform AI models: Troubleshooting.

## Troubleshooting

When selecting models other than the default, you might encounter the following issues.

### Model is not available

If you are using the default GitLab model for a GitLab Duo AI-native feature, GitLab might change the default model without notifying the user to maintain optimal performance and reliability.

If you have selected a specific model for a GitLab Duo AI-native feature, and that model is not available, there is no automatic fallback. The feature that uses this model is unavailable.

### No default GitLab Duo namespace

When using a GitLab Duo feature with a selected model, you might get an error that indicates that you need to set a default GitLab Duo namespace.

This issue occurs when you belong to multiple GitLab Duo namespaces or work on a project locally
that does not have a GitLab remote configured.

To resolve this, [set a default GitLab Duo namespace](../profile/preferences.md#set-a-default-gitlab-duo-namespace).

### Model selection for Agentic Chat in IDEs does not work

When selecting a model for Agentic Chat in your IDE, you might find that model
selection does not work.

To resolve this:

1. Check that the connection type for your IDE is set to WebSocket.
1. Ask your network administrator to make sure
   [WebSocket traffic to your GitLab instance is allowed](../../administration/gitlab_duo/configure/_index.md#allow-inbound-connections-from-clients-to-the-gitlab-instance).
