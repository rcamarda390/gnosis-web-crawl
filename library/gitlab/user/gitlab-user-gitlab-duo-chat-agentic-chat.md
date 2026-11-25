---
title: "GitLab Duo Agentic Chat"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo Agentic Chat."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-chat-agentic-chat-2.md
---

# GitLab Duo Agentic Chat

> Source: https://docs.gitlab.com/user/gitlab_duo_chat/agentic_chat · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo Agentic Chat.

- Tier: [Free](https://docs.gitlab.com/subscriptions/gitlab_credits.md#for-the-free-tier), Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated, GitLab Dedicated for Government

Model information:

- [Default LLM](by-subject/gitlab/user/gitlab-user-duo-agent-platform-model-selection.md)
- Available on [GitLab Duo with self-hosted models](https://docs.gitlab.com/administration/gitlab_duo_self_hosted/_index.md)

## GitLab Duo Agentic Chat (continued 1)

- VS Code [introduced on GitLab.com](https://gitlab.com/gitlab-org/gitlab/-/work_items/540917) in GitLab 18.1 as an [experiment](https://docs.gitlab.com/policy/development_stages_support.md) with a [flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named duo_agentic_chat. Disabled by default.
- VS Code [enabled on GitLab Self-Managed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/196688) in GitLab 18.2.
- GitLab UI [introduced on GitLab.com and GitLab Self-Managed](https://gitlab.com/gitlab-org/gitlab/-/issues/546140) in GitLab 18.2 [with feature flags](https://docs.gitlab.com/administration/feature_flags/_index.md) named duo_workflow_workhorse and duo_workflow_web_chat_mutation_tools. Both flags are enabled by default.
- Feature flag duo_agentic_chat enabled by default in GitLab 18.2.
- JetBrains IDEs [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-jetbrains-plugin/-/issues/1077) in GitLab 18.2.
- Changed to beta in GitLab 18.2.
- Visual Studio for Windows [introduced](https://gitlab.com/gitlab-org/editor-extensions/gitlab-visual-studio-extension/-/issues/245) in GitLab 18.3.
- [Added](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/201721) to GitLab Duo Core in GitLab 18.3.
- Feature flags duo_workflow_workhorse and duo_workflow_web_chat_mutation_tools [removed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/198487) in GitLab 18.4.
- [Introduced](https://gitlab.com/groups/gitlab-org/-/work_items/19213) GitLab Duo Agent Platform on GitLab Self-Managed (both with [self-hosted models](https://docs.gitlab.com/administration/gitlab_duo_self_hosted/_index.md) and cloud-connected GitLab models) in GitLab 18.4 as an [experiment](https://docs.gitlab.com/policy/development_stages_support.md#experiment) with a [feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named self_hosted_agent_platform. Disabled by default.
- GitLab Duo Agent Platform on GitLab Self-Managed changed from experiment to [beta](https://gitlab.com/groups/gitlab-org/-/epics/19402) in GitLab 18.5.

## GitLab Duo Agentic Chat (continued 2)

- [Updated default LLM](https://gitlab.com/gitlab-org/modelops/applied-ml/code-suggestions/ai-assist/-/issues/1541) to Claude Sonnet 4.5 in GitLab 18.6.
- Feature flag self_hosted_agent_platform [enabled](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/208951) in GitLab 18.7.
- [Updated default LLM](https://gitlab.com/groups/gitlab-org/-/epics/19998) to Claude Haiku 4.5 in GitLab 18.7.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/581872) in GitLab 18.8 with [flags](https://docs.gitlab.com/administration/feature_flags/_index.md) named agentic_chat_ga and ai_duo_agent_platform_ga_rollout_self_managed. Both flags are enabled by default. Feature flag duo_agentic_chat removed.
- Feature flags [self_hosted_agent_platform](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/218589), [agentic_chat_ga](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/219679), and [ai_duo_agent_platform_ga_rollout_self_managed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/219679) removed in GitLab 18.10.
- Available on the Free tier on GitLab.com with GitLab Credits in GitLab 18.10.

GitLab Duo Agentic Chat is an enhanced version of GitLab Duo Non-Agentic Chat. This new Chat can autonomously
perform actions on your behalf, to help you answer complex questions more comprehensively.

While the non-agentic Chat answers questions based on a single context, the agentic Chat searches,
retrieves, and combines information from multiple sources across your GitLab projects
to provide more thorough and relevant answers.

Agentic Chat can:
