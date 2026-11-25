---
title: "Value stream analytics: Edit a value stream"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/group/value_stream_analytics
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Value stream analytics: Edit a value stream."
relates_to:
  - by-subject/gitlab/user/gitlab-user-group-value-stream-analytics.md
  - by-subject/gitlab/user/gitlab-user-group-value-stream-analytics-7.md
  - by-subject/gitlab/user/gitlab-user-group-value-stream-analytics-9.md
---

# Value stream analytics

> Source: https://docs.gitlab.com/user/group/value_stream_analytics · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Value stream analytics: Edit a value stream.

## Edit a value stream

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

- Edit value stream [changed](https://gitlab.com/gitlab-org/gitlab/-/issues/381002) from a dialog to a page in GitLab 16.10 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named vsa_standalone_settings_page. Disabled by default.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/171856) in GitLab 17.7. Feature flag vsa_standalone_settings_page removed.

After you create a value stream, you can customize it to suit your purposes. To edit a value stream:

1. In the top bar, select Search or go to and find your project or group.
1. In the left sidebar, select Analyze > Value stream analytics.
1. From the value stream dropdown list, select the value stream you want to edit.
1. Next to the value stream dropdown list, select Edit.
1. Optional:
   - Rename the value stream.
   - Hide or re-order default stages.
   - Remove existing custom stages.
   - To add new stages, select Add a stage.
   - Select the start and end events for the stage.
1. Optional. To undo any modifications, select Restore value stream defaults.
1. Select Save Value Stream.

## Delete a value stream

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

To delete a custom value stream:

1. In the top bar, select Search or go to and find your project or group.
1. In the left sidebar, select Analyze > Value stream analytics.
1. From the value stream dropdown list, select the value stream you want to delete, then Delete (name of value stream).
1. To confirm, select Delete.

## View number of days for a cycle to complete

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

The Total time chart shows the average number of days it takes for development cycles to complete.
The chart shows data for the last 500 workflow items.

1. In the top bar, select Search or go to and find your project or group.
1. In the left sidebar, select Analyze > Value stream analytics.
1. Above the Filter results box, select a stage:
   - To view a summary of the cycle time for all stages, select Overview.
   - To view the cycle time for a specific stage, select a stage.
1. Optional. Filter the results:
   1. Select the Filter results text box.
   1. Select a parameter.
   1. Select a value or enter text to refine the results.
   1. To adjust the date range:
      - In the From field, select a start date.
      - In the To field, select an end date.

## Reaggregate data after upgrade

- Offering: GitLab Self-Managed

On large instances, when you upgrade the GitLab version and especially if several minor versions are skipped, the background aggregation processes might last longer. This delay can result in outdated data on the Value Stream Analytics page.
To speed up the aggregation process and avoid outdated data, in the [rails console](https://docs.gitlab.com/administration/operations/rails_console.md#starting-a-rails-console-session) you can invoke the synchronous aggregation snippet for a given group:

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
