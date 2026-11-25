---
title: "Webhook events: Emoji events"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhook_events
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Webhook events: Emoji events."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-25.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-27.md
---

# Webhook events

> Source: https://docs.gitlab.com/user/project/integrations/webhook_events · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webhook events: Emoji events.

## Emoji events

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/123952) in GitLab 16.2 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named emoji_webhooks. Disabled by default.
- [Enabled on GitLab.com](https://gitlab.com/gitlab-org/gitlab/-/issues/417288) in GitLab 16.3.
- [Enabled by default](https://gitlab.com/gitlab-org/gitlab/-/issues/417288) in GitLab 16.4.
- [Generally available](https://gitlab.com/gitlab-org/gitlab/-/issues/417288) in GitLab 17.5. Feature flag emoji_webhooks removed.

An emoji event is triggered when an [emoji reaction](by-subject/gitlab/user/gitlab-user-emoji-reactions.md) is added or removed on:

- Issues
- Merge requests
- Project snippets
- Wiki pages
- Comments on:
  - Issues
  - Merge requests
  - Project snippets
  - Wiki pages
  - Commits

The available values for object_attributes.action in the payload are:

- award to add a reaction
- revoke to remove a reaction

For a merge request or a comment on a merge request, the merge_request object in the payload
has the same fields as the object_attributes field of merge request events,
except action, actioned_at, oldrev, and system_action.

Request header:

```plaintext
X-Gitlab-Event: Emoji Hook
```

Payload example:
