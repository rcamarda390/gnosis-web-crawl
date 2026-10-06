---
title: "Work items"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/work_items
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Work items."
relates_to: ["gitlab-user-work-items-2"]
---

# Work items

> Source: https://docs.gitlab.com/user/work_items · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Work items.

{{< details >}}

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

Work items are the core elements for planning and tracking work in GitLab.
Planning and tracking product development often requires breaking work into smaller, manageable parts
while maintaining a connection to the bigger picture.
Work items are designed around this fundamental need, providing a unified way to represent units of
work at any level, from strategic initiatives to individual tasks.

The hierarchical nature of work items creates clear relationships between different levels of work,
helping teams understand how daily tasks contribute to larger goals and how strategic objectives break
down into actionable components.

This structure supports various planning frameworks like Scrum, Kanban, and portfolio management
approaches, while giving teams visibility into progress at every level.

## Work item types

GitLab supports the following work item types:

- [Issues](../project/issues/_index.md): Track tasks, features, and bugs.
- [Epics](../group/epics/_index.md): Manage large initiatives across multiple milestones and issues.
- [Tasks](../tasks.md): Track small units of work.
- [Objectives and key results](../okrs.md): Track strategic goals and their measurable outcomes.
- [Test cases](../../ci/test_cases/_index.md): Integrate test planning directly into your GitLab workflows.

You can also [configure work item types](configurable_work_item_types.md)
to create new types and control their availability across
groups and projects.

## View all work items

{{< history >}}

- [Introduced](https://gitlab.com/groups/gitlab-org/-/epics/11918) in GitLab 18.7 [with a feature flag](../../administration/feature_flags/_index.md) named `work_item_planning_view`. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/520452) in GitLab 18.10. Feature flag `work_item_planning_view` removed.

{{< /history >}}

The **Work items** list is the central place to view and manage all work item types
(such as issues, epics, and tasks) for a project or group. Use this view to
understand the full scope of work in your project or group and prioritize effectively.

In earlier versions of GitLab, issues and epics had separate list pages under
**Plan** > **Issues** and **Plan** > **Epics**. In GitLab 18.10 and later, these pages
are replaced by **Plan** > **Work items**, which consolidates all work item types in a
single view. If you had pinned **Issues** or **Epics** in the sidebar, **Work items** is
pinned in their place. URLs that contain `/epics/:iid` or `/issues/:iid` automatically
redirect to `/work_items/:iid`.

To view work items for a project or group:

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select **Plan** > **Work items**.
