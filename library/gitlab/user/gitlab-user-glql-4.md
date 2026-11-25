---
title: "GitLab Query Language (GLQL): Syntax"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/glql
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use GitLab Query Language (GLQL): Syntax."
relates_to:
  - by-subject/gitlab/user/gitlab-user-glql.md
  - by-subject/gitlab/user/gitlab-user-glql-3.md
  - by-subject/gitlab/user/gitlab-user-glql-5.md
---

# GitLab Query Language (GLQL)

> Source: https://docs.gitlab.com/user/glql · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitLab Query Language (GLQL): Syntax.

## Syntax

Analytics mode queries use the following structure:

````yaml
```glql
mode: analytics
query: type = <DataSource> and <filters>
dimensions: <dimension fields>
metrics: <metric fields>
sort: <field> <direction>
limit: <number>
```
````

| Parameter | Required | Description |
|-----------|----------|-------------|
| mode: analytics | Yes | Required to use analytics mode. |
| metrics | Yes | Aggregated values to compute. At least one metric is required. |
| dimensions | No | Fields to group results by. Select any combination, or omit entirely to return a single aggregated row. |
| sort | No | Sort fields must also appear in your selected dimensions or metrics. |
| limit | No | For lists, tables, stats, bar lists, and heat maps, rows per page, up to 100. Tables page through results with Previous and Next. Analytics-mode display types such as charts and stats fetch every page automatically when limit is omitted, up to 1,000 rows. On a column, line, bar, area, or diverging bar chart, limit sets how many values of the first dimension each page shows, with Previous and Next controls. The chart still fetches every row, up to 1,000, so limit does not make it load faster. See [Pagination support](https://docs.gitlab.com/user/display_types.md#pagination-support). |

## Field parameters

- [Introduced](https://gitlab.com/gitlab-org/glql/-/issues/130) in GitLab 19.3.
- List values in field parameters [introduced](https://gitlab.com/gitlab-org/glql/-/merge_requests/522) in GitLab 19.5.
- Fixed-day granularity values [introduced](https://gitlab.com/gitlab-org/glql/-/merge_requests/528) in GitLab 19.5.
- origin parameter [introduced](https://gitlab.com/gitlab-org/glql/-/merge_requests/529) in GitLab 19.5.

Some dimensions and metrics accept a parameter in parentheses after the field name.
If you omit the parameter, the field uses its default value.
You can pass the parameter by position (finished(weekly)) or by name (finished(granularity=weekly)).

A single positional argument binds to the field's first parameter, for example created(30d).
When you pass more than one parameter, use named syntax, for example
created(granularity=30d, origin=2026-07-16). Two positional arguments return an error.

For the fields that accept parameters and their default values, see the
[data source](https://docs.gitlab.com/user/data_sources/_index.md) pages.
To include the same field more than once with different parameters, see custom aliases.

For example, the following query returns the median pipeline duration in
weekly buckets:

````yaml
```glql
mode: analytics
query: type = Pipeline and project = "gitlab-org/gitlab" and finished >= -90d
dimensions: finished(weekly)
metrics: durationQuantile(0.5)
sort: finished desc
```
````

#### List values

Some parameters take a list. Write it in square brackets, for example name(key=[v1, v2]) or
name([v1, v2]). [] is the empty list. Numbers can be negative. A single value passed to a
list parameter is read as a one-item list, so userTier(8) equals userTier(thresholds=[8])
and totalCount(event="request_duo_chat_response") equals totalCount(event=["request_duo_chat_response"]).

Square brackets are for field parameters only. Filter lists in query still use parentheses,
for example status in (paused, failed).

#### Granularity
