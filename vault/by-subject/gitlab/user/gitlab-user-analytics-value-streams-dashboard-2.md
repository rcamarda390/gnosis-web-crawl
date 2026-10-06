---
title: "Value Streams Dashboard: DevSecOps metrics comparison"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/analytics/value_streams_dashboard
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Value Streams Dashboard: DevSecOps metrics comparison."
relates_to: ["gitlab-user-analytics-value-streams-dashboard", "gitlab-user-analytics-value-streams-dashboard-3"]
---

# Value Streams Dashboard

> Source: https://docs.gitlab.com/user/analytics/value_streams_dashboard · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Value Streams Dashboard: DevSecOps metrics comparison.

## DevSecOps metrics comparison

{{< history >}}

- Contributor count metric at the project level [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/474119) to GitLab.com in GitLab 18.0.
- DevSecOps metrics comparison tables [migrated](https://gitlab.com/gitlab-org/gitlab/-/issues/541489) to the `ai_impact_table` visualization in GitLab 18.5.

{{< /history >}}

The DevSecOps metrics comparison panels display metrics for a group or project over the past six months.
These visualizations help you understand whether the key DevSecOps metrics improve month over month. The Value Stream Dashboard displays three DevSecOps metric comparison panels:

- Lifecycle metrics
- DORA metrics (Ultimate only)
- Security metrics (Ultimate only, at least the **Developer** role)

In each comparison panel, you can:

- Compare the performance between groups, projects, and teams at a glance.
- Identify the teams and projects that are the largest value contributors, overperforming, or underperforming.
- Drill down the metrics for further analysis.

When you hover over a metric, a tooltip displays an explanation of the metric and a link to the related documentation page.

The **Change %** column also indicates a percentage increase or decrease of the metric value from the previous month, compared to six months prior.

The **Trend** column displays sparklines to help you identify patterns in metric trends (such as seasonal changes) over time.
The sparkline color ranges from blue to green, where green indicates a positive trend, and blue indicates a negative trend.

## DORA Performers score

{{< details >}}

- Tier: Ultimate

{{< /details >}}

The DORA Performers score panel is a group-level bar chart that visualizes the status of the organization's DevOps performance levels across different projects for the last full calendar month.

![A bar chart with DORA metrics for a group](img/vsd_dora_performers_score_v17_7.png)

The chart is a breakdown of your project's DORA scores, [categorized](https://cloud.google.com/blog/products/devops-sre/dora-2022-accelerate-state-of-devops-report-now-out) as high, medium, or low.
The chart aggregates all the child projects in the group.

The chart bars display the total number of projects per score category, calculated monthly.
To exclude data from the chart (for example, **Not included**), in the legend select the series you want to exclude.
Hovering over each bar reveals a dialog that explains the score's definition.

For example, if a project has a high score for deployment frequency (velocity), it means that the project has one or more deploys to production per day.

| Metric                  | High | Medium  | Low  | Description |
|-------------------------|------|---------|------|-------------|
| Deployment frequency    | ≥30  | 1-29    | \<1  | The number of deploys to production per day |
| Lead time for changes   | ≤7   | 8-29    | ≥30  | The number of days to go from code committed to code successfully running in production |
| Time to restore service | ≤1   | 2-6     | ≥7   | The number of days to restore service when a service incident or a defect that impacts users occurs |
| Change failure rate     | ≤15% | 16%-44% | ≥45% | The percentage of changes to production resulted in degraded service |

To learn more, see the blog post [Inside DORA Performers score in GitLab Value Streams Dashboard](https://about.gitlab.com/blog/inside-dora-performers-score-in-gitlab-value-streams-dashboard/).

#### Filter the panel by project topic

## DORA Performers score (cont. 1)

When you customize dashboards with a YAML configuration,
you can filter the displayed projects by assigned [topics](../project/project_topics.md).

```yaml
panels:
  - title: 'My dora performers scores'
    visualization: dora_performers_score
    queryOverrides:
      namespace: group/my-custom-group
      filters:
        projectTopics:
          - JavaScript
          - Vue.js
```

If multiple topics are provided, all topics must match for the project to be included in the results.
