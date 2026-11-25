---
title: "Value stream analytics: Value stream stage events"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/group/value_stream_analytics
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Value stream analytics: Value stream stage events."
relates_to:
  - by-subject/gitlab/user/gitlab-user-group-value-stream-analytics.md
  - by-subject/gitlab/user/gitlab-user-group-value-stream-analytics-3.md
---

# Value stream analytics

> Source: https://docs.gitlab.com/user/group/value_stream_analytics · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Value stream analytics: Value stream stage events.

## Value stream stage events

- Merge request first reviewer assigned event [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/466383) in GitLab 17.2. Reviewer assignment events in merge requests created or updated prior to GitLab 17.2 are not available for reporting.

Events are the building blocks that define when stages start and end.
Each event has a start and end time:

- Start event time marks when work begins in a stage (for example, when an issue is created).
- End event time marks when work completes in a stage (for example, when an issue is closed).

GitLab calculates stage duration based on the start and end event times, using this formula:
Stage duration = End event time - Start event time

Value stream analytics supports the following events:

- Issue closed
- Issue created
- Issue first added to a board
- Issue first added to iteration
- Issue first assigned
- Issue first associated with a milestone
- Issue first mentioned in a commit
- Issue label added
- Issue label removed
- Merge request closed
- Merge request created
- Merge request first assigned
- Merge request first committed
- Merge request first deployed to production
- Merge request label added
- Merge request label removed
- Merge request last approved
- Merge request last build finished
- Merge request last build started
- Merge request merged
- Merge request reviewer first assigned

Label events are not available for projects in a personal namespace, because the label must belong to a group.

You can share your ideas or feedback about stage events in
[issue 520962](https://gitlab.com/gitlab-org/gitlab/-/issues/520962).

## Stage measurement

Value stream analytics measures each stage from its start event to its end event.
Only items that have reached their end event are included in the stage time calculation.

By default, blocked issues are not included in the lifecycle overview.
However, you can use custom labels (for example workflow::blocked) to track them.

You can customize stages in value stream analytics based on pre-defined events.
To help you with the configuration, GitLab provides a pre-defined list of stages that you can use as a template.
For example, you can define a stage that starts when you add a label to an issue,
and ends when you add another label.

The following table gives an overview of the pre-defined stages in value stream analytics.
