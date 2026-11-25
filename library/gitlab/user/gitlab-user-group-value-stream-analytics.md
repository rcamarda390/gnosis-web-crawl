---
title: "Value stream analytics"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/group/value_stream_analytics
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Value stream analytics."
relates_to:
  - by-subject/gitlab/user/gitlab-user-group-value-stream-analytics-2.md
---

# Value stream analytics

> Source: https://docs.gitlab.com/user/group/value_stream_analytics · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Value stream analytics.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Value stream analytics calculates the duration of every stage of your software development process.
You can measure how much time it takes to go from an idea to production by tracking merge request or issue events.

You can configure value stream analytics for groups and projects.

Use value stream analytics to identify:

- The amount of time it takes to go from an idea to production.
- The velocity of a given project.
- Bottlenecks in the development process.
- Long-running issues or merge requests.
- Factors that cause your software development lifecycle to slow down.

Value stream analytics helps businesses:

- Visualize their end-to-end DevSecOps workstreams.
- Identify and solve inefficiencies.
- Optimize their workstreams to deliver more value, faster (for example, [reducing merge request review time](https://about.gitlab.com/blog/how-we-reduced-mr-review-time-with-value-stream-management/)).

For a click-through demo, see [the Value Stream Management product tour](https://gitlab.navattic.com/vsm).

Value stream analytics has a hierarchical structure:

- A value stream contains a value stream stage list.
- Each value stream stage list contains one or more stages.
- Each stage is defined by two events: start and end.

## Metrics

The Overview page in value stream analytics displays key metrics of the DevSecOps lifecycle performance for projects and groups.

### Lifecycle metrics

Value stream analytics includes the following lifecycle metrics:

- Lead time: Median time from when the issue was created to when it was closed.
- Cycle time: Median time between when an issue is first [referenced in the commit message](https://docs.gitlab.com/project/issues/crosslinking_issues.md#from-commit-messages) of a merge request and when that referenced issue is closed. You must include # followed by the issue number (for example, #123) in the commit message, otherwise no data is displayed. Cycle time is typically shorter than lead time because the merge request is created after the first commit.
- New issues: Number of new issues created.
- Deploys: Total number of deployments to production.

### DORA metrics

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

Value stream analytics includes the following [DORA](by-subject/gitlab/user/gitlab-user-analytics-dora-metrics.md) metrics:

- Deployment frequency
- Lead time for changes
- Time to restore service
- Change failure rate

DORA metrics are calculated based on data from the
[DORA API](https://docs.gitlab.com/api/dora/metrics.md).

If you have a GitLab Premium or Ultimate subscription:

- The number of successful deployments is calculated with DORA data.
- The data is filtered based on environment and environment tier.

## Value streams

A value stream is the entire work process that delivers value to customers.
Value streams are container objects for stages.
You can have multiple value streams per group, to focus on different aspects of the DevOps lifecycle.
For the maximum number of value streams and stages you can create, see
[value stream analytics limits](https://docs.gitlab.com/administration/instance_limits.md#value-stream-analytics-limits).

## Value stream stages

A stage represents an event pair (start and end events) with additional metadata, such as the name of the stage.
You can use value stream analytics with the built-in default stages, which you can reorder and hide.
You can also create and add custom stages that align with your specific development workflows.
