---
title: "Value stream analytics: Reaggregate data after upgrade"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/group/value_stream_analytics
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Value stream analytics: Reaggregate data after upgrade."
relates_to: ["gitlab-user-group-value-stream-analytics", "gitlab-user-group-value-stream-analytics-8", "gitlab-user-group-value-stream-analytics-10"]
---

# Value stream analytics

> Source: https://docs.gitlab.com/user/group/value_stream_analytics · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Value stream analytics: Reaggregate data after upgrade.

## Reaggregate data after upgrade

{{< details >}}

- Offering: GitLab Self-Managed

{{< /details >}}

On large instances, when you upgrade the GitLab version and especially if several minor versions are skipped, the background aggregation processes might last longer. This delay can result in outdated data on the Value Stream Analytics page.
To speed up the aggregation process and avoid outdated data, in the [rails console](../../../administration/operations/rails_console.md#starting-a-rails-console-session) you can invoke the synchronous aggregation snippet for a given group:

```ruby
group = Group.find(-1) # put your group id here
group_to_aggregate = group.root_ancestor

loop do
  cursor = {}
  context = Analytics::CycleAnalytics::AggregationContext.new(cursor: cursor)
  service_response = Analytics::CycleAnalytics::DataLoaderService.new(group: group_to_aggregate, model: Issue, context: context).execute

  if service_response.success? && service_response.payload[:reason] == :limit_reached
    cursor = service_response.payload[:context].cursor
  elsif service_response.success?
    puts "finished"
    break
  else
    puts "failed"
    break
  end
end

loop do
  cursor = {}
  context = Analytics::CycleAnalytics::AggregationContext.new(cursor: cursor)
  service_response = Analytics::CycleAnalytics::DataLoaderService.new(group: group_to_aggregate, model: MergeRequest, context: context).execute

  if service_response.success? && service_response.payload[:reason] == :limit_reached
    cursor = service_response.payload[:context].cursor
  elsif service_response.success?
    puts "finished"
    break
  else
    puts "failed"
    break
  end
end
```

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
