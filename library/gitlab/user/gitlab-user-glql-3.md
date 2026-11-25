---
title: "GitLab Query Language (GLQL): Syntax (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/glql
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Query Language (GLQL): Syntax (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-glql.md
  - by-subject/gitlab/user/gitlab-user-glql-2.md
  - by-subject/gitlab/user/gitlab-user-glql-4.md
---

# GitLab Query Language (GLQL)

> Source: https://docs.gitlab.com/user/glql · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Query Language (GLQL): Syntax (cont. 1).

## Syntax (cont. 1)

| Parameter     | Default                                       | Description |
| ------------- | --------------------------------------------- | ----------- |
| collapsed   | false                                       | Whether to collapse or expand the view. |
| description | None                                          | An optional description to display below the title. |
| display     | list                                        | How to display query results. For the available types, see Display types. |
| displayConfig | None                                        | Display-type-specific options, such as stacked for column charts. See [Display types](https://docs.gitlab.com/user/display_types.md). |
| fields      | title                                       | A comma-separated list of [fields](https://docs.gitlab.com/user/fields.md) to include in the view. |
| limit       | 100                                         | How many items to display on the first page. The maximum value is 100. |
| sort        | updated desc                                | The [field to sort the data by](https://docs.gitlab.com/user/fields.md) followed by a sort order (asc or desc). |
| title       | Embedded table view or Embedded list view | A title displayed at the top of the embedded view. |

#### Pagination

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/502701) in GitLab 18.2.

Embedded views display the first page of results by default.
The limit parameter controls the number of items shown.

To load the next page, in the last row, select Load more.

#### Field functions

To create dynamically generated columns, use functions in the fields parameters in views.
For a full list, see [Functions in embedded views](https://docs.gitlab.com/user/functions.md#functions-in-embedded-views).

#### Custom field aliases

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/535558) in GitLab 18.0.

To rename a table view's column to a custom value, use the AS syntax keyword to alias fields.

## Syntax (cont. 2)

````yaml
```glql
display: list
fields: title, labels("workflow::*") AS "Workflow", labels("priority::*") AS "Priority"
limit: 5
query: type = Issue AND project = "gitlab-org/gitlab" AND assignee = currentUser() AND state = opened
```
````

This source displays a view with columns Title, Workflow, and Priority.

An alias cannot start with __, because GitLab reserves that prefix.

## Display types

The display parameter controls how an embedded view renders query results, for example as a
list, table, or column chart. By default, results display as a list.

For the full list of display types and their configuration, see
[GLQL display types](https://docs.gitlab.com/user/display_types.md).

## View actions

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/184788) in GitLab 17.11.
- Reload action [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/537310) in GitLab 18.0.

When a view appears on a page, use the View actions 
dropdown list to take an action on it.

Supported actions:

| Action        | Description                                                    |
| ------------- | -------------------------------------------------------------- |
| View source   | View the source of the view.                                   |
| Copy source   | Copy the source of the view to clipboard.                      |
| Copy contents | Copy the table or list contents to clipboard. |
| Reload        | Reload this view.                                              |

## Analytics mode

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

- [Introduced](https://gitlab.com/groups/gitlab-org/-/work_items/21212) in GitLab 19.1.

GLQL supports an analytics mode for data sources that provide
aggregated metrics. Analytics mode queries use dimensions and metrics
instead of fields to group and aggregate data.

Some data sources support both standard and analytics mode.
See each [data source](https://docs.gitlab.com/user/data_sources/_index.md) page for supported modes.
