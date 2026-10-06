---
title: "To-Do List: How a user's To-Do List is affected when their access changes"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/todos
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use To-Do List: How a user's To-Do List is affected when their access changes."
relates_to: ["gitlab-user-todos", "gitlab-user-todos-2"]
---

# To-Do List

> Source: https://docs.gitlab.com/user/todos · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use To-Do List: How a user's To-Do List is affected when their access changes.

## How a user's To-Do List is affected when their access changes

For security reasons, GitLab deletes to-do items when a user no longer has access to a related resource.
For example, if the user no longer has access to an issue, merge request, epic, project, or group,
GitLab deletes the related to-do items.

This process occurs in the hour after their access changes. Deletion is delayed to
prevent data loss, in case the user's access was accidentally revoked.

## Related topics

- [Issues](project/issues/_index.md)
- [Merge requests](project/merge_requests/_index.md)
- [Epics](group/epics/_index.md)
- [Designs](project/issues/design_management.md)
- [Incidents](../operations/incident_management/incidents.md)
- [Objective or key results](okrs.md)
- [Tasks](tasks.md)
