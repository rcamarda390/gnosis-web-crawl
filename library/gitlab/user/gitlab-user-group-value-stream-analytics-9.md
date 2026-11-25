---
title: "Value stream analytics: Access permissions"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/group/value_stream_analytics
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Value stream analytics: Access permissions."
relates_to:
  - by-subject/gitlab/user/gitlab-user-group-value-stream-analytics.md
  - by-subject/gitlab/user/gitlab-user-group-value-stream-analytics-8.md
---

# Value stream analytics

> Source: https://docs.gitlab.com/user/group/value_stream_analytics · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Value stream analytics: Access permissions.

## Access permissions

Access permissions for value stream analytics depend on the project type.

| Project type | Permissions                                       |
|--------------|---------------------------------------------------|
| Public       | Anyone can access.                                |
| Internal     | Any authenticated user can access.                |
| Private      | Any user with the Reporter, Developer, Maintainer, or Owner role can access. |

## Feature availability

Value stream analytics offers features for projects and groups, with availability varying by tier.

- In the Free tier, value stream analytics does not aggregate data. It queries the database directly where the date range filter is applied to the creation date of issues and merge requests. You can view value stream analytics with pre-defined default stages.
- In the Premium and Ultimate tier, value stream analytics aggregates data and applies the date range filter on the end event. You can also create, edit, and delete value streams.

| Feature                                              | Group (Premium, Ultimate)                                                                        | Project (Premium, Ultimate)        | Project (Free) |
|------------------------------------------------------|-----------------------------------------------------------------------------------------------|---------------------------------|----------------------|
| Create custom value streams | Yes | Yes | No Only one value stream (default) is present with the default stages |
| Create custom stages | Yes | Yes | No |
| Filtering (for example, by author, label, milestone) | Yes | Yes | Yes |
| Stage time chart | Yes | Yes | No |
| Total time chart | Yes | Yes | No |
| Task by type chart | Yes | No | No |
| DORA Metrics | Yes | Yes | No |
| Cycle time and lead time summary (Lifecycle metrics) | Yes | Yes | No |
| New issues, commits, and deploys (Lifecycle metrics) | Yes Excluding commits | Yes | Yes |
| Uses aggregated backend | Yes | Yes | No |
| Date filter behavior                                 | Filters items [finished in the date range](https://gitlab.com/groups/gitlab-org/-/work_items/6046) | Filters items by creation date. | Filters items by creation date. |
| Authorization                                        | At least reporter                                                                             | At least reporter               | Can be public        |

## Troubleshooting

### 100% CPU utilization by Sidekiq cronjob:analytics_cycle_analytics

It is possible that value stream analytics background jobs
strongly impact performance by monopolizing CPU resources.

To recover from this situation:

1. Disable the feature for all projects in [the Rails console](https://docs.gitlab.com/administration/operations/rails_console.md),
   and remove existing jobs:

   ```ruby
   Project.find_each do |p|
     p.analytics_access_level='disabled';
     p.save!
   end

   Analytics::CycleAnalytics::GroupStage.delete_all
   Analytics::CycleAnalytics::Aggregation.delete_all
   ```

1. Configure a [Sidekiq routing](https://docs.gitlab.com/administration/sidekiq/processing_specific_job_classes.md)
   with for example a single feature_category=value_stream_management
   and multiple feature_category!=value_stream_management entries.
   Find other relevant queue metadata in the
   [Enterprise Edition list](https://docs.gitlab.com/administration/sidekiq/processing_specific_job_classes.md#list-of-available-job-classes).
1. Enable value stream analytics for one project after another.
   You might need to tweak the Sidekiq routing further according to your performance requirements.
