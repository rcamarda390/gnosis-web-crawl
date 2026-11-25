---
title: "Webhook events: Deployment approval and rejection events (cont. 2)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhook_events
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Webhook events: Deployment approval and rejection events (cont. 2)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-21.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-23.md
---

# Webhook events

> Source: https://docs.gitlab.com/user/project/integrations/webhook_events · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webhook events: Deployment approval and rejection events (cont. 2).

## Deployment approval and rejection events (cont. 2)

The approval and lifecycle webhooks are independent. A deployment that goes
through the approval workflow produces multiple webhooks with the same
deployment_id. When a deployment enters the awaiting-approval state, a
status: "blocked" event fires first. Subsequent approval or rejection
actions then produce their own events.

The events fire in the following order:

1. When the deployment first enters the awaiting-approval state, a
   status: "blocked" event fires. This is the deployment lifecycle event
   and does not include approval fields.
1. A rejection then produces status: "rejected" (with approver and
   approval), followed by status: "failed" for the same deployment when
   the deployment job is dropped. The failed event is the existing legacy
   lifecycle event and does not include approval fields.
1. A final approval produces status: "approved", followed later by
   status: "running" when the deployment job starts, and then a terminal
   event such as status: "success" or status: "failed".

For guidance on handling duplicate failure alerts caused by a rejection, see
[Troubleshooting webhooks](by-subject/gitlab/user/gitlab-user-project-integrations-webhooks-troubleshooting.md).

## Group member events

- Tier: Premium, Ultimate

- Access request events [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/163094) in GitLab 17.4.

These events are triggered for [group webhooks](by-subject/gitlab/user/gitlab-user-project-integrations-webhooks.md) only.

Member events are triggered when:

- A user is added as a group member.
- The access level of a user changes.
- The expiration date for user access is updated.
- A user is removed from the group.
- A user requests access to the group.
- An access request is denied.

## Add member to group

Request header:

```plaintext
X-Gitlab-Event: Member Hook
```

Payload example:

```json
{
  "created_at": "2020-12-11T04:57:22Z",
  "updated_at": "2020-12-11T04:57:22Z",
  "group_name": "webhook-test",
  "group_path": "webhook-test",
  "group_id": 100,
  "user_username": "test_user",
  "user_name": "Test User",
  "user_email": "testuser@webhooktest.com",
  "user_id": 64,
  "group_access": "Guest",
  "group_plan": null,
  "expires_at": "2020-12-14T00:00:00Z",
  "event_name": "user_add_to_group"
}
```

## Update member access level or expiration date

Request header:

```plaintext
X-Gitlab-Event: Member Hook
```

Payload example:

```json
{
  "created_at": "2020-12-11T04:57:22Z",
  "updated_at": "2020-12-12T08:48:19Z",
  "group_name": "webhook-test",
  "group_path": "webhook-test",
  "group_id": 100,
  "user_username": "test_user",
  "user_name": "Test User",
  "user_email": "testuser@webhooktest.com",
  "user_id": 64,
  "group_access": "Developer",
  "group_plan": null,
  "expires_at": "2020-12-20T00:00:00Z",
  "event_name": "user_update_for_group"
}
```

## Remove member from group

Request header:

```plaintext
X-Gitlab-Event: Member Hook
```

Payload example:

```json
{
  "created_at": "2020-12-11T04:57:22Z",
  "updated_at": "2020-12-12T08:52:34Z",
  "group_name": "webhook-test",
  "group_path": "webhook-test",
  "group_id": 100,
  "user_username": "test_user",
  "user_name": "Test User",
  "user_email": "testuser@webhooktest.com",
  "user_id": 64,
  "group_access": "Guest",
  "group_plan": null,
  "expires_at": "2020-12-14T00:00:00Z",
  "event_name": "user_remove_from_group"
}
```
