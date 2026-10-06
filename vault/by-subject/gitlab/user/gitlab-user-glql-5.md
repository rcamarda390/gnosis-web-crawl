---
title: "GitLab Query Language (GLQL): Field parameters (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/glql
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use GitLab Query Language (GLQL): Field parameters (cont. 1)."
relates_to: ["gitlab-user-glql", "gitlab-user-glql-4", "gitlab-user-glql-6"]
---

# GitLab Query Language (GLQL)

> Source: https://docs.gitlab.com/user/glql · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitLab Query Language (GLQL): Field parameters (cont. 1).

## Field parameters (cont. 1)

Square brackets are for field parameters only. Filter lists in `query` still use parentheses,
for example `status in (paused, failed)`.

#### Granularity

Every date dimension accepts a `granularity` parameter. Accepted values are `daily`, `weekly`,
`monthly`, or a fixed number of days from `1d` to `399d`, for example `created(30d)`. You can
write the day count bare (`created(30d)`), quoted (`created("30d")`), or by name
(`created(granularity=30d)`).

Fixed-day buckets are counted from the Unix epoch (January 1, 1970) unless you anchor them with
`origin`, so they rarely line up with your date filter on their own.

Each data source page lists the default granularity per dimension.

#### Origin

`origin` is an optional second parameter on every date dimension. It sets the instant from which
fixed-day buckets are counted.

The value is an ISO 8601 date or date-time. Write a date bare, like filter dates
(`origin=2026-07-16`). A date-time must be quoted (`origin="2026-07-16T00:00:00Z"`). A time zone
offset is converted to UTC. Fractional seconds are not accepted.
Bucket labels use calendar dates and do not show time-of-day boundaries, so an `origin` with a time
of day labels each bucket by the UTC date it starts on.

`origin` is only valid with a fixed-day granularity. Both `created(granularity=weekly, origin=...)`
and `created(origin=...)` alone, which uses the calendar default, return an error.

Relative values such as `-60d` or `today()` are not accepted. Support is proposed in
[issue 230](https://gitlab.com/gitlab-org/glql/-/work_items/230).

For example, this query compares merge requests merged in two consecutive 30-day periods:

````yaml
```glql
title: "Merge requests merged per 30-day period"
display: table
mode: analytics
query: type = MergeRequest and group = "gitlab-org" and merged >= 2026-07-16 and merged < 2026-09-14
dimensions: merged(granularity=30d, origin=2026-07-16) as "Period"
metrics: totalCount as "Merge requests"
sort: merged asc
```
````

## Field parameters (cont. 2)

The `origin` aligns the 30-day buckets with the start of the selected period, so the query returns
one row per period. Empty buckets are omitted.

## Custom aliases

{{< history >}}

- Duplicate parameterized fields with unique aliases [introduced](https://gitlab.com/gitlab-org/glql/-/issues/153) in GitLab 19.3.

{{< /history >}}

Use the `as` keyword to rename dimension or metric columns:

```plaintext
dimensions: language as "Language", ideName as "IDE"
metrics: totalCount as "Total", acceptanceRate as "Acceptance Rate"
```

You can include the same [parameterized field](#field-parameters) more than
once with different parameters:

```plaintext
metrics: durationQuantile(0.5) as "Median", durationQuantile(0.95) as "p95"
```

When you duplicate a field:

- Every duplicated field must have a unique alias.
- Aliases must be unique across all dimensions and metrics.
- Fields that accept no parameters cannot be duplicated.
- Duplicated fields must be sorted by their alias. For example, `sort: Median desc`.
- Aliases used in `sort` must be a single word.

## Sorting

Sort by any field that appears in your selected dimensions or metrics.
You cannot sort by a field that is not in your selected dimensions or metrics.
For fields with a [custom alias](#custom-aliases), you can sort by either the alias or the original field name.
If the same field is duplicated with different parameters, you must sort by the alias.

```plaintext
sort: acceptanceRate desc
```

Multiple sort fields are supported:

```plaintext
sort: totalCount desc, acceptanceRate asc
```

## Example

The following query returns Code Suggestions acceptance rate by language
for the last 30 days, sorted by acceptance rate:

````yaml
```glql
display: table
mode: analytics
query: type = CodeSuggestion and timestamp >= -30d
dimensions: language as "Language"
metrics: totalCount as "Total", acceptanceRate as "Acceptance Rate"
sort: acceptanceRate desc
```
````

For more information, see the examples for a specific [data source](data_sources/_index.md).
