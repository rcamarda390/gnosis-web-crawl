---
title: "Webhook events: Project and group access token events"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhook_events
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Webhook events: Project and group access token events."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-27.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-29.md
---

# Webhook events

> Source: https://docs.gitlab.com/user/project/integrations/webhook_events · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webhook events: Project and group access token events.

## Project and group access token events

- full_path attribute [added](https://gitlab.com/gitlab-org/gitlab/-/issues/465421) in GitLab 17.4.
- 60 and 30 day notifications [generally available](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/173792) in GitLab 17.7.

Access token expiry events trigger before an [access token](https://docs.gitlab.com/security/tokens/_index.md) expires.
These events trigger:

- Seven days before the token expires
- 30 days before the token expires (requires configuration)
- 60 days before the token expires (requires configuration)

For information on configuring the 30-day and 60-day notifications, see:

- [Add additional webhook triggers for project access token expiration](by-subject/gitlab/user/gitlab-user-project-settings.md).
- [Add additional webhook triggers for group access token expiration](https://docs.gitlab.com/user/group/manage.md#add-additional-webhook-triggers-for-group-access-token-expiration).

The available values for event_name in the payload are:

- expiring_access_token

Request header:

```plaintext
X-Gitlab-Event: Resource Access Token Hook
```

Payload example for project:

## Project and group access token events (cont. 1)

```json
{
  "object_kind": "access_token",
  "project": {
    "id": 7,
    "name": "Flight",
    "description": "Eum dolore maxime atque reprehenderit voluptatem.",
    "web_url": "https://example.com/flightjs/Flight",
    "avatar_url": null,
    "git_ssh_url": "ssh://git@example.com/flightjs/Flight.git",
    "git_http_url": "https://example.com/flightjs/Flight.git",
    "namespace": "Flightjs",
    "visibility_level": 0,
    "path_with_namespace": "flightjs/Flight",
    "default_branch": "master",
    "ci_config_path": null,
    "homepage": "https://example.com/flightjs/Flight",
    "url": "ssh://git@example.com/flightjs/Flight.git",
    "ssh_url": "ssh://git@example.com/flightjs/Flight.git",
    "http_url": "https://example.com/flightjs/Flight.git"
  },
  "object_attributes": {
    "user_id": 90,
    "created_at": "2024-01-24T16:27:40.000Z",
    "id": 25,
    "name": "acd",
    "expires_at": "2024-01-26",
    "last_used_at": "2024-01-20T10:15:30.000Z"
  },
  "event_name": "expiring_access_token"
}
```

Payload example for group:

```json
{
  "object_kind": "access_token",
  "group": {
    "group_name": "Twitter",
    "group_path": "twitter",
    "group_id": 35,
    "full_path": "twitter"
  },
  "object_attributes": {
    "user_id": 90,
    "created_at": "2024-01-24T16:27:40.000Z",
    "id": 25,
    "name": "acd",
    "expires_at": "2024-01-26",
    "last_used_at": "2024-01-20T10:15:30.000Z"
  },
  "event_name": "expiring_access_token"
}
```
