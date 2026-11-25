---
title: "DevOps Research and Assessment (DORA) metrics: Change failure rate"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/analytics/dora_metrics
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use DevOps Research and Assessment (DORA) metrics: Change failure rate."
relates_to:
  - by-subject/gitlab/user/gitlab-user-analytics-dora-metrics.md
  - by-subject/gitlab/user/gitlab-user-analytics-dora-metrics-2.md
  - by-subject/gitlab/user/gitlab-user-analytics-dora-metrics-4.md
---

# DevOps Research and Assessment (DORA) metrics

> Source: https://docs.gitlab.com/user/analytics/dora_metrics · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use DevOps Research and Assessment (DORA) metrics: Change failure rate.

## Change failure rate

Change failure rate is how often a change causes a failure in production.

Software leaders can use the change failure rate metric to gain insights into the quality of the code being shipped.
High change failure rate may indicate an inefficient deployment process or insufficient automated testing coverage.

### How change failure rate is calculated

In GitLab, change failure rate is measured as the percentage of deployments that cause an incident in production in a given time period.
GitLab calculates change failure rate as the number of incidents divided by the number of deployments to a production environment. This calculation assumes:

- [GitLab incidents](https://docs.gitlab.com/operations/incident_management/incidents.md) are tracked.
- All incidents are production incidents, regardless of the environment.
- Change failure rate is used primarily as high-level stability tracking, which is why in a given day, all incidents and deployments are aggregated into a joined daily rate. Adding specific relations between deployments and incidents is proposed in [issue 444295](https://gitlab.com/gitlab-org/gitlab/-/issues/444295).
- Change failure rate calculates duplicate incidents as separate entries, which results in double counting. [Issue 480920](https://gitlab.com/gitlab-org/gitlab/-/issues/480920) proposes a solution for a more accurate calculation.

For example, if you have 10 deployments (considering one deployment per day) with two incidents on the first day and one incident on the last day, then your change failure rate is 0.3.

### How to improve change failure rate

The first step is to benchmark the quality and stability, between groups and projects. Next, you should consider:

- Finding the right balance between stability and throughput (Deployment frequency and Lead time for changes), and not sacrificing quality for speed.
- Improving the efficacy of code review processes.
- Adding automated testing.

## DORA custom calculation rules

- Tier: Ultimate
- Offering: GitLab Self-Managed
- Status: Experiment

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/96561) in GitLab 15.4 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named dora_configuration. Disabled by default. This feature is an [experiment](https://docs.gitlab.com/policy/development_stages_support.md).

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

This feature is an [experiment](https://docs.gitlab.com/policy/development_stages_support.md).
To join the list of users testing this feature, [here is a suggested test flow](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/96561#steps-to-check-on-localhost).
If you find a bug, [open an issue here](https://gitlab.com/groups/gitlab-org/-/work_items/11490).
To share your use cases and feedback, comment in [epic 11490](https://gitlab.com/groups/gitlab-org/-/work_items/11490).
