---
title: "Work items"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/work_items
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Work items."
relates_to:
  - by-subject/gitlab/user/gitlab-user-work-items-2.md
---

# Work items

> Source: https://docs.gitlab.com/user/work_items · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Work items.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Work items are the core elements for planning and tracking work in GitLab.
Issues, epics, tasks, and the other types listed on this page are all work items.
They share one framework, so you view and manage them together in one list.

Use work items to break large goals into smaller units of work, from strategic initiatives
to individual tasks.
Each unit stays connected to the goal it supports.

Work items form a hierarchy, so you can see how each task contributes to a larger goal.
This structure supports planning frameworks like Scrum, Kanban, and portfolio management,
and shows progress at every level.

## Work item types

GitLab supports the following work item types:

- [Issues](https://docs.gitlab.com/project/issues/_index.md): Track tasks, features, and bugs.
- [Epics](https://docs.gitlab.com/group/epics/_index.md): Manage large initiatives across multiple milestones and issues.
- [Tasks](https://docs.gitlab.com/tasks.md): Track small units of work.
- [Objectives and key results](by-subject/gitlab/user/gitlab-user-okrs.md): Track strategic goals and their measurable outcomes.
- [Incidents](https://docs.gitlab.com/operations/incident_management/incidents.md): Track and resolve service disruptions.
- [Service Desk tickets](https://docs.gitlab.com/project/service_desk/_index.md): Respond to support requests that arrive by email.
- [Test cases](https://docs.gitlab.com/ci/test_cases/_index.md): Integrate test planning directly into your GitLab workflows.

Incidents open on their own details page, with incident-specific sections such as alerts and timeline events.

You can also [configure work item types](https://docs.gitlab.com/user/configurable_work_item_types.md)
to create new types and control their availability across
groups and projects.

## View all work items

- [Introduced](https://gitlab.com/groups/gitlab-org/-/epics/11918) in GitLab 18.7 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named work_item_planning_view. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/work_items/520452) in GitLab 18.10. Feature flag work_item_planning_view removed.

The list is the central place to view and manage all work item types
(such as issues, epics, and tasks) for a project or group. Use this view to
understand the full scope of work in your project or group and prioritize effectively.

The list replaces the separate and lists.
If you had pinned or, is pinned in their place.
URLs that contain /epics/:iid or /issues/:iid redirect to /work_items/:iid.

To view work items for a project or group:

1. In the top bar, select and find your project or group.
1. In the left sidebar, select >.

In the Premium and Ultimate tiers, you can also view work items as a board grouped by status.
For more information, see [board view](https://docs.gitlab.com/user/board_view.md).
