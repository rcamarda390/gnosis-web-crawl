---
title: "GitLab Query Language (GLQL)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/glql
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Query Language (GLQL)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-glql-2.md
---

# GitLab Query Language (GLQL)

> Source: https://docs.gitlab.com/user/glql · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Query Language (GLQL).

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

- [Introduced](https://gitlab.com/groups/gitlab-org/-/work_items/14767) in GitLab 17.4 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named glql_integration. Disabled by default.
- Enabled on GitLab.com in GitLab 17.4 for a subset of groups and projects.
- [Changed](https://gitlab.com/gitlab-org/gitlab/-/issues/476990) from experiment to beta in GitLab 17.10.
- [Enabled on GitLab.com, GitLab Self-Managed, and GitLab Dedicated](https://gitlab.com/gitlab-org/gitlab/-/work_items/476990) in GitLab 17.10.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/554870) in GitLab 18.3. Feature flag glql_integration removed.

GitLab Query Language (GLQL) is a single query language for all of GitLab.
Use it to filter and embed content from anywhere in the platform, using familiar syntax.

Embed queries in Markdown code blocks.
An embedded view is the rendered output of a GLQL source code block.

Share your feedback in the [embedded views, powered by GLQL, feedback issue](https://gitlab.com/gitlab-org/gitlab/-/issues/509792).

## Query syntax

The query syntax consists primarily of logical expressions. These expressions follow the
syntax of <field> <operator> <value> and ....

## Data sources

GLQL can query different data sources such as work items, merge requests, pipelines, jobs, and projects.

For a full list of supported data sources, see [GLQL data sources](https://docs.gitlab.com/user/data_sources/_index.md).

## Fields

Use fields to filter, display, and sort results.

The fields you can use depend on the data source you are querying.
For a full list of supported fields, operators, and values for each data source,
see [GLQL fields](https://docs.gitlab.com/user/fields.md).

## Operators

- Combining = with another comparison on the same date or range field [changed](https://gitlab.com/gitlab-org/glql/-/merge_requests/516) to return an error in GitLab 19.5. Previously only one of the two conditions was applied.
- not in operator [introduced](https://gitlab.com/gitlab-org/glql/-/merge_requests/537) in GitLab 19.5 for list filters on analytics data sources.
- An empty list with the in operator [changed](https://gitlab.com/gitlab-org/glql/-/merge_requests/549) to return an error in GitLab 19.6. Previously, analytics data sources returned no rows and other data sources ignored the filter.
- More than one = comparison on the same single-value field, such as milestone = "a" and milestone = "b", [changed](https://gitlab.com/gitlab-org/glql/-/merge_requests/579) to return an error in GitLab 19.7. Previously, the query matched either value. To match any of several values, use in.

Comparison operators:

| GLQL operator | Description                             | Equivalent in search   |
|---------------|-----------------------------------------|------------------------|
| =           | Equals / Includes all in list           | is (equal to)        |
| !=          | Doesn't equal / Isn't contained in list | is not (equal to)    |
| in          | Contained in list                       | or / is one of     |
| not in      | Not contained in list                   | is not one of        |
| > | Greater than | No |
| < | Less than | No |
| >= | Greater than or equal to | No |
| <= | Less than or equal to | No |

Logical operators: Only and is supported.
or is indirectly supported for some fields by using the in comparison operator.

The not in operator excludes every value in a list, for example
flowType not in ("chat", "agentic_chat/v1"). It is available on the analytics
data source fields that list it. Use != to exclude a single value.

Lists used with in or not in must contain at least one value.

## Operators (cont. 1)

> [!note]
> On fields where = selects a range, such as a single day on date fields or an exact count on
> range filters like activeDays, you cannot combine = with another comparison on the same
> field. For example, created = 2024-01-01 and created > 2023-01-01 returns an error.
> Use either the equality or the range. This applies to every data source and mode.
