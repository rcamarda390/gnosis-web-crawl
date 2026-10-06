---
title: "DevOps Research and Assessment (DORA) metrics"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/analytics/dora_metrics
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use DevOps Research and Assessment (DORA) metrics."
relates_to: ["gitlab-user-analytics-dora-metrics-2"]
---

# DevOps Research and Assessment (DORA) metrics

> Source: https://docs.gitlab.com/user/analytics/dora_metrics · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use DevOps Research and Assessment (DORA) metrics.

{{< details >}}

- Tier: Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

[DevOps Research and Assessment (DORA)](https://cloud.google.com/blog/products/devops-sre/using-the-four-keys-to-measure-your-devops-performance) metrics
deliver evidence-based insights about your DevOps performance.
These four key measurements demonstrate how fast your team delivers changes
and how well those changes perform in production.
When tracked consistently, DORA metrics highlight improvement opportunities
across your software delivery process.

Use DORA metrics for strategic decision-making, to justify process improvement investments to stakeholders,
or to compare your team's performance against industry benchmarks to identify competitive advantages.

The four DORA metrics measure two critical aspects of DevOps:

- **Velocity metrics** track how quickly your organization delivers software:
  - [Deployment frequency](#deployment-frequency): How often code is deployed to production
  - [Lead time for changes](#lead-time-for-changes): How long it takes code to reach production
- **Stability metrics** measure your software's reliability:
  - [Change failure rate](#change-failure-rate): How often deployments cause production failures
  - [Time to restore service](#time-to-restore-service): How quickly service recovers after failures

The dual focus on velocity and stability metrics helps leaders find the optimal balance between speed and quality in their delivery workflows.

<i class="fa-youtube-play" aria-hidden="true"></i>
For a video explanation, see [DORA metrics: User analytics](https://www.youtube.com/watch?v=jYQSH4EY6_U) and [GitLab speed run: DORA metrics](https://www.youtube.com/watch?v=1BrcMV6rCDw).

## Deployment frequency

Deployment frequency is the frequency of successful deployments to production over the given date range (hourly, daily, weekly, monthly, or yearly).

Software leaders can use the deployment frequency metric to understand how often the team successfully deploys software to production, and how quickly the team can respond to customers' requests or new market opportunities.
High deployment frequency means you can get feedback sooner and iterate faster to deliver improvements and features.

## How deployment frequency is calculated

In GitLab, deployment frequency is measured by the average number of deployments per day to a given environment, based on the deployment's end time (its `finished_at` property).
GitLab calculates the deployment frequency from the number of finished deployments on the given day. Only successful deployments (`Deployment.statuses = success`) are counted.

The calculation takes into account the production `environment tier` or the environments named `production/prod`. The environment must be part of the production deployment tier for its deployment information to appear on the graphs.

You can configure DORA metrics for different environments by specifying `other` under the `environment_tiers` parameter in the [`.gitlab/insights.yml` file](../project/insights/_index.md#configuration).

> [!note]
> Deployment frequency is calculated as the average (mean), unlike the other DORA metrics that use the median, which is preferred because it provides a more accurate and reliable view of performance.
> This difference is because deployment frequency was added to GitLab prior to adopting the DORA framework, and the calculation of this metric remained unchanged when it was incorporated into other reports.
> [Issue 499591](https://gitlab.com/gitlab-org/gitlab/-/issues/499591) proposes offering the option to customize the calculation method for each metric, choosing between mean and median.

## How to improve deployment frequency

The first step is to benchmark the cadence of code releases between groups and projects. Next, you should consider:

- Adding automated testing.
- Adding automated code validation.
- Breaking the changes down into smaller iterations.
