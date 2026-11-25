---
title: "Webhook events: Job events"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhook_events
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Webhook events: Job events."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-17.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-19.md
---

# Webhook events

> Source: https://docs.gitlab.com/user/project/integrations/webhook_events · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webhook events: Job events.

## Job events

- build_status_changed_at and build_status_changed_at_iso [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/266428) in GitLab 19.7.

Job events are triggered when the status of a job changes. Trigger jobs are excluded.

The commit.id in the payload is the ID of the pipeline, not the ID of the commit.

Job events triggered by blocked users are not processed.

When the sidekiq_concurrency_limit_use_free_slots_Ci::ExecuteBuildHooksWorker feature flag is enabled, events might arrive out of order.
The flag is disabled by default.
Under high load, an event for a later status can arrive before an event for an earlier status of the same job.
The build_status field describes the job's status when the event occurred, not necessarily its current status.

The build_status_changed_at and build_status_changed_at_iso fields contain the time
of the status change in build_status.
For success, failed, and canceled jobs, this is the same time as build_finished_at.
For statuses without a recorded time, such as skipped, manual, or preparing, these fields contain the time the job was last updated.
If the job is no longer in one of these statuses, these fields are null.
Use these fields to order job events chronologically, because
webhooks can be delivered out of order or after a delay.
Events with null in these fields cannot be ordered this way.

Request header:

```plaintext
X-Gitlab-Event: Job Hook
```

Payload example:
