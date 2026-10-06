---
title: "Webhook events: Reviewer state tracking"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhook_events
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Webhook events: Reviewer state tracking."
relates_to: ["gitlab-user-project-integrations-webhook-events", "gitlab-user-project-integrations-webhook-events-12", "gitlab-user-project-integrations-webhook-events-14"]
---

# Webhook events

> Source: https://docs.gitlab.com/user/project/integrations/webhook_events · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Webhook events: Reviewer state tracking.

## Reviewer state tracking

The `reviewers` array in merge request webhook payloads includes a `state` field for each reviewer. The `state` field indicates the current review state of the reviewer:

- `unreviewed`: Reviewer has not yet reviewed the merge request
- `review_started`: Reviewer has started their review but not completed it
- `reviewed`: Reviewer has completed their review
- `requested_changes`: Reviewer has requested changes to be made
- `approved`: Reviewer has approved the merge request
- `unapproved`: Reviewer had previously approved but their approval was removed

The following example shows a reviewers array (partial payload):

```json
{
  "reviewers": [
    {
      "id": 6,
      "name": "User1",
      "username": "user1",
      "state": "unreviewed",
      "avatar_url": "http://www.gravatar.com/avatar/e64c7d89f26bd1972efa854d13d7dd61?s=80&d=identicon",
      "email": "user1@example.com"
    }
  ]
}
```

## Re-request review events

When a reviewer is re-requested for a merge request, a webhook is triggered with `action: "update"` containing enhanced information in the `changes` object. The changes payload includes:

- **Previous state** (first array): Shows the reviewer's state before the re-request, with `re_requested: false`
- **Current state** (second array): Shows the reviewer's updated state after the re-request, with `re_requested: true` for re-requested reviewers
- **State transitions**: Demonstrates how the reviewer's state changed (for example, from `approved` to `unreviewed`)

The following example shows re-request review changes (partial payload):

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
          "state": "approved",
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
          "state": "unreviewed",
          "re_requested": true,
          "avatar_url": "http://www.gravatar.com/avatar/e64c7d89f26bd1972efa854d13d7dd61?s=80&d=identicon",
          "email": "user1@example.com"
        }
      ]
    ]
  }
}
```

## Submit review events

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/592358) in GitLab 19.3.

{{< /history >}}

When a reviewer submits a review, GitLab triggers a webhook with `action: "update"` that reflects the reviewer's new state.
This applies whether the reviewer requests changes, marks the review as reviewed, approves, or unapproves.
The `changes` object contains the reviewer's previous state in the first array and the updated state in the second array.
For example, a reviewer who requests changes transitions from `review_started` to `requested_changes`.

The `re_requested` field is `false` in both arrays because a submitted review is not a re-request.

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
