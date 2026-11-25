---
title: "AI Catalog: Item visibility"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/ai_catalog
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use AI Catalog: Item visibility."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-ai-catalog.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-ai-catalog-3.md
---

# AI Catalog

> Source: https://docs.gitlab.com/user/duo_agent_platform/ai_catalog · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI Catalog: Item visibility.

## Item visibility

- Restricted visibility [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/603253) in GitLab 19.3 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named ai_catalog_internal_visibility. Enabled by default.
- Generally available in GitLab 19.4. Feature flag ai_catalog_internal_visibility removed.

When you create an agent or flow, you select a project to manage it and choose whether the item is
public, private, or restricted.
Visibility controls who can view, turn on, and run the item.
These rules apply to custom agents, external agents, and flows.
They also apply when a custom flow uses an agent as a subagent.
The agent must be at least as visible as the flow that references it.
For more information, see [include](https://docs.gitlab.com/user/duo_agent_platform/flows/custom_flows_schema.md#include).

## Public items

- Can be viewed by anyone and can be turned on in any project that meets the prerequisites.

## Private items

- Can be viewed only by members of the managing project who have the Guest, Planner, Reporter,
  Developer, Maintainer, or Owner role.
- Cannot be turned on in projects other than the managing project.

You cannot make a public or restricted item private if the item has been turned on by a project other
than the managing project.

## Restricted items

- Can be viewed and used by members of any project in the top-level group of the managing project.
- Can be turned on in other projects in the same top-level group.
- Cannot be viewed or turned on outside that top-level group.
- Cannot be viewed in the AI Catalog in Explore.
- Cannot be created from the AI Catalog in Explore.

You cannot make a public item restricted if the item has been turned on by a project outside of that
top-level group.

#### Restricted items and shared projects or groups

GitLab lets you [share a project or group](by-subject/gitlab/user/gitlab-user-project-members-sharing-projects-groups.md) into another
project or group.
The restricted visibility rules for turning on items consider only the actual top-level group of the managing project.
It does not consider shared project or group relationships.

A collaborator who gains access to a project or group through a share can view, turn on, and run restricted
items only while working inside that shared container.
The share does not extend restricted access into the collaborator's own top-level group.

## Confine the AI Catalog to a group hierarchy

- Offering: GitLab.com

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/594617) in GitLab 19.0.

In a top-level group, you can confine the AI Catalog so that, for a project in that group hierarchy, users can
see, turn on, and run only:

- Foundational agents and flows maintained by GitLab.
- Public agents and flows owned by projects in the same top-level group hierarchy.
- Private agents and flows owned by the project itself.

Agents and flows owned by projects outside the hierarchy are:

- Hidden from the AI Catalog.
- Blocked from being turned on.
- Blocked from running, even if a project previously turned them on.

You can configure this setting only on a top-level group. It applies to all projects
in that hierarchy. Changes to this setting are recorded in the audit log.

Prerequisites:

- You must have the Owner role for the top-level group.

To confine the AI Catalog to your group hierarchy:

1. In the top bar, select Search or go to and find your top-level group.
1. Select Settings > GitLab Duo.
1. Select Change configuration.
1. In the Data and privacy section, under AI Catalog, select the Confine the AI Catalog to this group checkbox.
1. Select Save changes.

## Delete an item

When you delete an agent or flow, GitLab removes it from the instance.
If a project other than the managing project has turned on the item,
or a custom flow uses the item as a subagent, GitLab hides the item instead.
The item is no longer listed in the AI Catalog, and no project can turn it on.
For the steps, see
[delete an agent](https://docs.gitlab.com/user/duo_agent_platform/agents/custom.md#delete-an-agent) and [delete a flow](https://docs.gitlab.com/user/duo_agent_platform/flows/custom.md#delete-a-flow).

## Related topics

- [Agents](by-subject/gitlab/user/gitlab-user-duo-agent-platform-agents.md)
- [External agents](https://docs.gitlab.com/user/duo_agent_platform/agents/external.md)
