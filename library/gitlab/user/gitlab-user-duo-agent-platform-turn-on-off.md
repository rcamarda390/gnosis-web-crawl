---
title: "Control GitLab Duo Agent Platform availability"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/turn_on_off
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Control GitLab Duo Agent Platform availability."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-turn-on-off-2.md
---

# Control GitLab Duo Agent Platform availability

> Source: https://docs.gitlab.com/user/duo_agent_platform/turn_on_off · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-11-25 · Task: Use Control GitLab Duo Agent Platform availability.

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

GitLab Duo Agent Platform is on by default.
Agent Platform includes a [set of features](by-subject/gitlab/user/gitlab-user-duo-agent-platform.md).

To use Agent Platform, [GitLab Credits](https://docs.gitlab.com/subscriptions/gitlab_credits.md) are required.

You can turn Agent Platform on or off:

- On GitLab.com: For top-level groups.
- On GitLab Self-Managed: For instances.

To configure tool governance for Agent Platform, see [agent tool governance](https://docs.gitlab.com/user/ai-governance/tool-governance.md).

## Turn GitLab Duo Agent Platform on or off

### On GitLab.com

- Tier: [Free](https://docs.gitlab.com/subscriptions/gitlab_credits.md#for-the-free-tier), Premium, Ultimate

- Available on the Free tier on GitLab.com with GitLab Credits in GitLab 18.10.

Prerequisites:

- The Owner role for the top-level group.

To turn Agent Platform on or off for a top-level group:

1. In the top bar, select Search or go to and find your top-level group.
1. Select Settings > GitLab Duo.
1. Select Change configuration.
1. Under GitLab Duo Agent Platform, select or clear the Turn on GitLab Duo Agentic Chat, agents, and flows checkbox.
1. Select Save changes.

Agent Platform availability changes for all subgroups and projects.

When Agent Platform is turned off, the following features are hidden:

- Related settings for flows and
  [foundational agents](https://docs.gitlab.com/user/duo_agent_platform/agents/foundational_agents/_index.md#turn-foundational-agents-on-or-off).
- The AI Catalog.

### On GitLab Self-Managed

Prerequisites:

- Administrator access.
- An instance with one of the following:
  - An active GitLab Duo Pro, Enterprise, or Self-Hosted add-on with a paid license.
  - Active GitLab Credits.

To turn Agent Platform on or off for an instance:

1. In the upper-right corner, select Admin.
1. In the left sidebar, select GitLab Duo.
1. Select Change configuration.
1. Under GitLab Duo Agent Platform, select or clear the Turn on GitLab Duo Agentic Chat, agents, and flows checkbox.
1. Select Save changes.

When Agent Platform is turned off, the following features are hidden:

- Related settings for flows,
  [foundational agents](https://docs.gitlab.com/user/duo_agent_platform/agents/foundational_agents/_index.md#turn-foundational-agents-on-or-off),
  and the GitLab Duo CLI.
- The AI Catalog.

## Lock GitLab Duo on

- [Introduced](https://gitlab.com/groups/gitlab-org/-/work_items/21844) in GitLab 19.1.

Turn GitLab Duo on for all users, regardless of group or project settings.

When you set GitLab Duo availability to Always on,
experiment and beta features are not automatically turned on.
To use experiment and beta features, you must
turn them on separately.

On GitLab.com:

Prerequisites:

- The Owner role for the top-level group.

To lock GitLab Duo on for a top-level group:

1. In the top bar, select Search or go to and find your top-level group.
1. In the left sidebar, select Settings > GitLab Duo.
1. Select Change configuration.
1. Under GitLab Duo availability, select Always on.
1. Select Save changes.

GitLab Duo is locked on for all subgroups and projects.
Users with the Owner role for a subgroup or project cannot turn GitLab Duo off.

On GitLab Self-Managed:

Prerequisites:

- Administrator access.
- An instance with one of the following:
  - An active GitLab Duo Pro, Enterprise, or Self-Hosted add-on with a paid license.
  - Active GitLab Credits.

To lock GitLab Duo on for an instance:

1. In the upper-right corner, select Admin.
1. In the left sidebar, select GitLab Duo.
1. Select Change configuration.
1. Under GitLab Duo availability, select Always on.
1. Select Save changes.

GitLab Duo is locked on for all groups, subgroups, and projects.
Users with the Owner role for a group, subgroup, or project cannot turn GitLab Duo off.

## Turn GitLab Duo on or off

GitLab Duo is on by default.
You can turn GitLab Duo on or off:

- On GitLab.com: For top-level groups, other groups or subgroups, and projects.
- On GitLab Self-Managed: For instances, groups or subgroups, and projects.
