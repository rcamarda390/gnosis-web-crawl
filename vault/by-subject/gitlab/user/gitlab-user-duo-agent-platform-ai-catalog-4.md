---
title: "AI Catalog: Private items"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/ai_catalog
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use AI Catalog: Private items."
relates_to: ["gitlab-user-duo-agent-platform-ai-catalog", "gitlab-user-duo-agent-platform-ai-catalog-3"]
---

# AI Catalog

> Source: https://docs.gitlab.com/user/duo_agent_platform/ai_catalog · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use AI Catalog: Private items.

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

GitLab lets you [share a project or group](../project/members/sharing_projects_groups.md) into another
project or group.
The restricted visibility rules around enablement consider only the actual top-level group of the managing project.
It does not consider shared project or group relationships.

A collaborator who gains access to a project or group through a share can view, enable, and run restricted
items only while working inside that shared container.
The share does not extend restricted access into the collaborator's own top-level group.

## Confine the AI Catalog to a group hierarchy

{{< details >}}

- Offering: GitLab.com

{{< /details >}}

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/594617) in GitLab 19.0.

{{< /history >}}

In a top-level group, you can confine the AI Catalog so that, for a project in that group hierarchy, users can
see, enable, and run only:

- Foundational agents and flows maintained by GitLab.
- Public agents and flows owned by projects in the same top-level group hierarchy.
- Private agents and flows owned by the project itself.

Agents and flows owned by projects outside the hierarchy are:

- Hidden from the AI Catalog.
- Blocked from being enabled.
- Blocked from running, even if a project previously enabled them.

You can configure this setting only on a top-level group. It applies to all projects
in that hierarchy. Changes to this setting are recorded in the audit log.

Prerequisites:

- You must have the Owner role for the top-level group.

To confine the AI Catalog to your group hierarchy:

1. In the top bar, select **Search or go to** and find your top-level group.
1. Select **Settings** > **GitLab Duo**.
1. Select **Change configuration**.
1. In the **Data and privacy** section, under **AI Catalog**, select the **Confine the AI Catalog to this group** checkbox.
1. Select **Save changes**.

## Related topics

- [Agents](agents/_index.md)
- [External agents](agents/external.md)
