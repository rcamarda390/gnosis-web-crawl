---
title: "Work items: Filter work items"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/work_items
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Work items: Filter work items."
relates_to:
  - by-subject/gitlab/user/gitlab-user-work-items.md
  - by-subject/gitlab/user/gitlab-user-work-items-3.md
---

# Work items

> Source: https://docs.gitlab.com/user/work_items · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Work items: Filter work items.

## Filter work items

The list shows all work item types by default. To view a specific type
(for example, only issues or only epics), use the filter.

To filter the work items list:

1. At the top of the page, from the filter bar, select a filter, operator, and its value.
   For example, to view only epics, select the filter, operator, and value Epic.
1. Optional. Add more filters to refine your search.
1. Press <kbd>Enter</kbd> or select the search icon .

#### Available filters

- Filtering by description [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/536876) in GitLab 18.3.

These filters are available for work items:

- Assignee
  - Operators: is, is not one of, is one of
- Author
  - Operators: is, is not one of, is one of
- Confidential
  - Values: Yes, No
- Contact
  - Operators: is
- Status
  - Operators: is
- Health status
  - Operators: is, is not
- Iteration
  - Operators: is, is not
- Label
  - Operators: is, is not one of, is one of
- Milestone
  - Operators: is, is not
- My reaction
  - Operators: is, is not
- Organization
  - Operators: is
- Parent
  - Operators: is, is not
  - Values: Any Issue, Epic, Objective
- Release
  - Operators: is, is not
- Search within
  - Operators: Titles, Descriptions
- State
  - Values: Any, Open, Closed
- Type
  - Values: Issue, Incident, Task, Epic, Objective, Key Result, Test case
- Weight
  - Operators: is, is not

To access filters you've used recently, on the left side of the filter bar, select the
  dropdown list.

## Sort work items

- Sorting by status [introduced](https://gitlab.com/groups/gitlab-org/-/epics/18638) in GitLab 18.5 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named work_item_status_mvc2. Enabled by default.
- Sorting by status [generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/576610) in GitLab 18.6. Feature flag work_item_status_mvc2 removed.

Sort the list of work items by the following:

- Created date
- Updated date
- Start date
- Due date
- Title
- Status
- Weight

To change the sorting criteria:

1. On the right of the filter bar, select to open the display preferences drawer.
1. At the top of the drawer, select the dropdown list.

To change the sort order between ascending and descending:

1. On the right of the filter bar, select to open the display preferences drawer.
1. At the top of the drawer, next to the dropdown list, select Sort direction ( or).

For more information about sorting logic, see
[sorting and ordering issue lists](https://docs.gitlab.com/project/issues/sorting_issue_lists.md).

## Subscribe to an RSS feed of the work item list

GitLab provides an RSS feed of the work item list.

To subscribe to the feed:

1. In the top bar, select and find your project or group.
1. In the left sidebar, select >.
1. Optional. Apply filters to narrow the list.
1. In the upper-right corner, select >.

By default, the feed contains all work item types. If you applied filters, the feed matches
those filters instead.

The feed URL contains a [feed token](https://docs.gitlab.com/security/tokens/_index.md#feed-token) that
authenticates you as the feed reader.
