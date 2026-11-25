---
title: "Webhook events: Project and group deploy token events"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhook_events
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Webhook events: Project and group deploy token events."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-28.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-30.md
---

# Webhook events

> Source: https://docs.gitlab.com/user/project/integrations/webhook_events · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webhook events: Project and group deploy token events.

## Project and group deploy token events

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/196804) in GitLab 18.4 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named project_deploy_token_expiring_notifications. Disabled by default.

Deploy token expiry events trigger before a [deploy token](https://docs.gitlab.com/security/tokens/_index.md) expires.
These events trigger:

- Seven days before the token expires.
- 30 days before the token expires.
- 60 days before the token expires.

The available values for event_name in the payload are:

- expiring_deploy_token

Request header:

```plaintext
X-Gitlab-Event: Resource Deploy Token Hook
```

Payload example for project:

```json
{
  "object_kind": "deploy_token",
  "project": {
    "id": 2,
    "name": "Gitlab Test",
    "description": "Voluptates sit architecto quos distinctio.",
    "web_url": "https://gitlab.example.com/gitlab-org/gitlab-test",
    "avatar_url": null,
    "git_ssh_url": "ssh://git@gitlab.example.com:2222/gitlab-org/gitlab-test.git",
    "git_http_url": "https://gitlab.example.com/gitlab-org/gitlab-test.git",
    "namespace": "Gitlab Org",
    "visibility_level": 10,
    "path_with_namespace": "gitlab-org/gitlab-test",
    "default_branch": "master",
    "ci_config_path": null,
    "homepage": "https://gitlab.example.com/gitlab-org/gitlab-test",
    "url": "ssh://git@gitlab.example.com:2222/gitlab-org/gitlab-test.git",
    "ssh_url": "ssh://git@gitlab.example.com:2222/gitlab-org/gitlab-test.git",
    "http_url": "https://gitlab.example.com/gitlab-org/gitlab-test.git"
  },
  "object_attributes": {
    "id": 79,
    "name": "seven-days-6days",
    "expires_at": "2025-08-03T07:57:25.000Z",
    "created_at": "2025-07-28T07:57:25.000Z",
    "revoked": false,
    "deploy_token_type": "project_type"
  },
  "event_name": "expiring_deploy_token"
}
```

## Vulnerability events

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/169701) in GitLab 17.7 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named vulnerabilities_as_webhook_events. Disabled by default.
- Creating an event when a vulnerability is created or when an issue is linked to a vulnerability [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/176064) in GitLab 17.8.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/528397) in GitLab 17.11. Feature flag vulnerabilities_as_webhook_events removed.

A vulnerability event is triggered when:

- A vulnerability is created.
- A vulnerability's [status is changed](https://docs.gitlab.com/user/application_security/vulnerabilities/_index.md#vulnerability-status-values).
- An issue is linked to a vulnerability.

Request header:

```plaintext
X-Gitlab-Event: Vulnerability Hook
```

Payload example:
