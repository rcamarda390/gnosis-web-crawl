---
title: "Webhook events: Submit review events"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhook_events
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Webhook events: Submit review events."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-13.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-15.md
---

# Webhook events

> Source: https://docs.gitlab.com/user/project/integrations/webhook_events · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webhook events: Submit review events.

## Submit review events

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/592358) in GitLab 19.3.

When a reviewer submits a review, GitLab triggers a webhook with action: "update" that reflects the reviewer's new state.
This applies whether the reviewer requests changes, marks the review as reviewed, approves, or unapproves.
The changes object contains the reviewer's previous state in the first array and the updated state in the second array.
For example, a reviewer who requests changes transitions from review_started to requested_changes.

The re_requested field is false in both arrays because a submitted review is not a re-request.

The following example shows submit review changes (partial payload):

```json
{
  "object_kind": "merge_request",
  "event_type": "merge_request",
  "object_attributes": {
    "action": "update"
  },
  "changes": {
    "reviewers": [
      [
        {
          "id": 6,
          "name": "User1",
          "username": "user1",
          "state": "review_started",
          "re_requested": false,
          "avatar_url": "http://www.gravatar.com/avatar/e64c7d89f26bd1972efa854d13d7dd61?s=80&d=identicon",
          "email": "user1@example.com"
        }
      ],
      [
        {
          "id": 6,
          "name": "User1",
          "username": "user1",
          "state": "requested_changes",
          "re_requested": false,
          "avatar_url": "http://www.gravatar.com/avatar/e64c7d89f26bd1972efa854d13d7dd61?s=80&d=identicon",
          "email": "user1@example.com"
        }
      ]
    ]
  }
}
```

## Complete payload example

Request header:

```plaintext
X-Gitlab-Event: Merge Request Hook
```

The following example is a complete merge request webhook payload for an open action.
Deprecated fields are omitted for clarity. For a list of deprecated fields and their
recommended alternatives, see deprecated fields.
