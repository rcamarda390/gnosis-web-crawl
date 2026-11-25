---
title: "Webhook events: Events triggered for group webhooks only"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhook_events
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Webhook events: Events triggered for group webhooks only."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-3.md
---

# Webhook events

> Source: https://docs.gitlab.com/user/project/integrations/webhook_events · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webhook events: Events triggered for group webhooks only.

## Events triggered for group webhooks only

| Event type                                 | Trigger |
|--------------------------------------------|---------|
| Group member event | A user is added or removed from a group, or a user's access level or access expiration date changes. |
| Project event           | A project is created or deleted in a group. |
| Subgroup event         | A subgroup is created or removed from a group. |

> [!note]
> If an author has no public email listed in their
> [GitLab profile](https://gitlab.com/-/user_settings/profile), the email attribute in the
> webhook payload displays a value of [REDACTED].

## Push events

Push events are triggered when you push to the repository, except when:

- You push tags.
- A single push includes changes for more than three branches by default
  (depending on the [push_event_hooks_limit setting](https://docs.gitlab.com/api/settings.md#available-settings)).

If you push more than 20 commits at once, the commits
attribute in the payload contains information about the newest 20 commits only.
Loading detailed commit data is expensive, so this restriction exists for performance reasons.
The total_commits_count attribute contains the actual number of commits.

> [!note]
> A separate setting, push_event_activities_limit, controls whether GitLab creates
> individual push events or a bulk push event in the activity feed. For more information, see
> [Push event activities limit](https://docs.gitlab.com/administration/settings/push_event_activities_limit.md).

If you create and push a branch without any new commits, the
commits attribute in the payload is empty.

Request header:

```plaintext
X-Gitlab-Event: Push Hook
```

Payload example:
