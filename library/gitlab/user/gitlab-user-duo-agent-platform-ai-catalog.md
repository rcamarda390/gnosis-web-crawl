---
title: "AI Catalog"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/ai_catalog
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use AI Catalog."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-ai-catalog-2.md
---

# AI Catalog

> Source: https://docs.gitlab.com/user/duo_agent_platform/ai_catalog · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI Catalog.

- Tier: [Free](https://docs.gitlab.com/subscriptions/gitlab_credits.md#for-the-free-tier), Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Model information:

- For the models used by agents and flows, see [Agent Platform AI models](by-subject/gitlab/user/gitlab-user-duo-agent-platform-model-selection.md).

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/549914) in GitLab 18.5 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named global_ai_catalog. Enabled on GitLab.com as an [experiment](https://docs.gitlab.com/policy/development_stages_support.md).
- Support for external agents [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/207610) in GitLab 18.6 with a flag named ai_catalog_third_party_flows. Enabled on GitLab.com as an [experiment](https://docs.gitlab.com/policy/development_stages_support.md).
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/issues/568176) to beta in GitLab 18.7.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/585273) in GitLab 18.8.
- Feature flag global_ai_catalog [removed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/223135) in 18.10.
- Available on the Free tier on GitLab.com with GitLab Credits in GitLab 18.10.

The AI Catalog is a central list of agents and flows.
Add these agents and flows to your project to get started orchestrating agentic AI tasks.

Use the AI Catalog to:

- Discover agents and flows created by the GitLab team and community members.
- Create custom agents and flows, and share them with other users.
- Turn on agents and flows in your projects to use them across the GitLab Duo Agent Platform.

## View the AI Catalog

- Ability to use the GitLab Duo sidebar to view the AI Catalog [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/592493) in GitLab 18.11.

Prerequisites:

- Meet the [GitLab Duo Agent Platform prerequisites](by-subject/gitlab/user/gitlab-user-duo-agent-platform.md).
- Have the [Agent Platform turned on](by-subject/gitlab/user/gitlab-user-duo-agent-platform-turn-on-off.md).
- On GitLab Self-Managed, have [GitLab Duo turned on for the instance](by-subject/gitlab/user/gitlab-user-duo-agent-platform-turn-on-off.md).
- To turn on agents and flows from the AI Catalog:
  - In a group, you must have the Maintainer or Owner role.
  - In a project, you must have the Maintainer or Owner role.

To view the AI Catalog, you can either:

- Use the top bar:
  1. In the top bar, select Search or go to > Explore.
  1. Select AI Catalog.
- Use the GitLab Duo sidebar:
  1. In the top bar, select Search or go to and find your project.
  1. On the GitLab Duo sidebar, select GitLab Duo AI Catalog .

A list of agents is displayed.

On GitLab Self-Managed, the following agents are not displayed in the AI Catalog:

- Custom agents created on GitLab.com.
- GitLab-managed external agents that have not been [added to the instance](https://docs.gitlab.com/user/duo_agent_platform/agents/external.md#add-gitlab-managed-agents-to-other-instances).

To view available flows, select the Flows tab.

To determine which project manages an item, select the item and see the Managed by field.
