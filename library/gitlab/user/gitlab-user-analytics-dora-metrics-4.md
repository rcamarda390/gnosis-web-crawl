---
title: "DevOps Research and Assessment (DORA) metrics: Multi-branch rule for lead time for changes"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/analytics/dora_metrics
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use DevOps Research and Assessment (DORA) metrics: Multi-branch rule for lead time for changes."
relates_to:
  - by-subject/gitlab/user/gitlab-user-analytics-dora-metrics.md
  - by-subject/gitlab/user/gitlab-user-analytics-dora-metrics-3.md
  - by-subject/gitlab/user/gitlab-user-analytics-dora-metrics-5.md
---

# DevOps Research and Assessment (DORA) metrics

> Source: https://docs.gitlab.com/user/analytics/dora_metrics · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use DevOps Research and Assessment (DORA) metrics: Multi-branch rule for lead time for changes.

## Multi-branch rule for lead time for changes

Unlike the default calculation of lead time for changes, this calculation rule allows measuring multi-branch operations with a single deployment job for each operation.
For example, from development job on development branch, to staging job on staging branch, to production job on production branch.

This calculation rule has been implemented by updating the dora_configurations table with the target branches that are part of the development flow.
This way, GitLab can recognize the branches as one, and filter out other merge requests.

This configuration changes how daily DORA metrics are calculated for the selected project, but doesn't affect other projects, groups, or users.

This feature supports only project-level propagation.

To do this, in the Rails console run the following command:

```ruby
my_project = Project.find_by_full_path('group/subgroup/project')
Dora::Configuration.create!(project: my_project, branches_for_lead_time_for_changes: ['master', 'main'])
```

To update an existing configuration, run the following command:

```ruby
my_project = Project.find_by_full_path('group/subgroup/project')
record = Dora::Configuration.where(project: my_project).first
record.branches_for_lead_time_for_changes = ['development', 'staging', 'master', 'main']
record.save!
```

## Without using GitLab CI/CD pipelines

Deployment frequency is calculated based on the deployments record, which is created for typical push-based deployments.
These deployment records are not created for pull-based deployments, for example when Container Images are connected to GitLab with an agent.

To track DORA metrics in these cases, you can [create a deployment record](https://docs.gitlab.com/api/deployments.md#create-a-deployment) using the Deployments API.
You must set the environment name where the deployment tier is configured, because the tier variable is specified for the given environment, not for the deployments.
For more information, see how to [track deployments of an external deployment tool](https://docs.gitlab.com/ci/environments/external_deployment_tools.md).

## With Jira

- Deployment frequency and lead time for changes are calculated based on GitLab CI/CD and Merge Requests (MRs), and do not require Jira data.
- Time to restore service and change failure rate require [GitLab incidents](https://docs.gitlab.com/operations/incident_management/manage_incidents.md) for the calculation. For more information, see how to measure these metrics with external incidents and the [Jira incident replicator guide](https://gitlab.com/smathur/jira-incident-replicator).

## With external incidents

You can measure the time to restore service and change failure rate for incident management.

For PagerDuty, you can [set up a webhook](https://docs.gitlab.com/operations/incident_management/manage_incidents.md#using-the-pagerduty-webhook)
to automatically create a GitLab incident for each PagerDuty incident.
This configuration requires you to make changes in both PagerDuty and GitLab.

For other incident management tools, you can set up the
[HTTP integration](https://docs.gitlab.com/operations/incident_management/integrations.md#alerting-endpoints),
and use it to automatically:

1. [Create an incident when an alert is triggered](https://docs.gitlab.com/operations/incident_management/manage_incidents.md#automatically-when-an-alert-is-triggered).
1. [Close incidents via recovery alerts](https://docs.gitlab.com/operations/incident_management/manage_incidents.md#automatically-close-incidents-via-recovery-alerts).
