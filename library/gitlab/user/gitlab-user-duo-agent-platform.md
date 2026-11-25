---
title: "GitLab Duo Agent Platform"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Duo Agent Platform."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-2.md
---

# GitLab Duo Agent Platform

> Source: https://docs.gitlab.com/user/duo_agent_platform · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Duo Agent Platform.

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Model information:

- LLM: Anthropic [Claude Sonnet 4](https://www.anthropic.com/claude/sonnet)
- Available on [GitLab Duo with self-hosted models](https://docs.gitlab.com/administration/gitlab_duo_self_hosted/_index.md)

- Introduced as a [beta](https://docs.gitlab.com/policy/development_stages_support.md) in GitLab 18.2.
- For GitLab Duo Agent Platform on GitLab Self-Managed instances (both with [self-hosted models](https://docs.gitlab.com/administration/gitlab_duo_self_hosted/_index.md) and cloud-connected GitLab models), [introduced](https://gitlab.com/groups/gitlab-org/-/work_items/19213) in GitLab 18.4, as an [experiment](https://docs.gitlab.com/policy/development_stages_support.md#experiment) with a [feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named self_hosted_agent_platform. Disabled by default.
- Feature flag self_hosted_agent_platform [enabled](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/208951) in GitLab 18.7.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/585273) in GitLab 18.8.
- GitLab Duo Agent Platform and GitLab Credits supported on GitLab 18.8 and later.
- Feature flag self_hosted_agent_platform [removed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/218589) in GitLab 18.9.

The GitLab Duo Agent Platform is an AI-native solution that embeds multiple
intelligent assistants ("agents")
throughout the software development lifecycle.

- Instead of following a linear workflow, collaborate asynchronously with AI agents.
- Delegate routine tasks, from code refactoring and security scans to research,
  to specialized AI agents.

To get started, see
[Get started with the GitLab Duo Agent Platform](by-subject/gitlab/user/gitlab-user-get-started-get-started-agent-platform.md).

## Prerequisites

To use the Agent Platform:

- Have [GitLab Duo turned on](by-subject/gitlab/user/gitlab-user-duo-agent-platform-turn-on-off.md).
- If you do not have GitLab Duo Pro or Enterprise,
  have [GitLab Duo Core turned on](by-subject/gitlab/user/gitlab-user-duo-agent-platform-turn-on-off.md) for the top-level group or instance.
- In GitLab 18.9 and earlier, you cannot use the Agent Platform with the GitLab Duo Enterprise add-on.
  To use the Agent Platform with GitLab Duo Enterprise, upgrade to GitLab 18.10 or later.
- Depending on your GitLab version:
  - In GitLab 18.8 and later, have the [Agent Platform turned on](by-subject/gitlab/user/gitlab-user-duo-agent-platform-turn-on-off.md).
  - In GitLab 18.7 and earlier, have [beta and experimental features turned on](by-subject/gitlab/user/gitlab-user-duo-agent-platform-turn-on-off.md).
- For GitLab Self-Managed, [configure your instance](https://docs.gitlab.com/administration/gitlab_duo/configure/_index.md).
- For GitLab Duo Self-Hosted, install a [self-hosted AI Gateway](https://docs.gitlab.com/install/install_ai_gateway.md) with the Agent Platform service.

To use the Agent Platform in your local environment:

- Install an editor extension and authenticate with GitLab.
- Have a project in a [group namespace](by-subject/gitlab/user/gitlab-user-namespace.md).
- Have the Developer, Maintainer, or Owner role.

## Generally available features

These features are generally available and consume [GitLab Credits](https://docs.gitlab.com/subscriptions/gitlab_credits.md) when used.

Features available on the Free tier require the purchase of [GitLab Credits](https://docs.gitlab.com/subscriptions/gitlab_credits.md#for-the-free-tier).
