---
title: "Webhook events: System-initiated merge request events"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhook_events
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Webhook events: System-initiated merge request events."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-12.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-14.md
---

# Webhook events

> Source: https://docs.gitlab.com/user/project/integrations/webhook_events · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webhook events: System-initiated merge request events.

## System-initiated merge request events

Some merge request events are triggered automatically by the system, such as when approvals are reset
due to new commit pushes. These system-initiated webhook events are only triggered by push events,
and include more fields in the payload:

- object_attributes.system: A boolean field. If true, the event was triggered by the system. If false, a user action
  triggered the event.
- object_attributes.system_action: A string field, present only when system is true. Provides more context about
  the system action. Available values are:

  - approvals_reset_on_push: The project has enabled Reset approvals on push, and new commits were pushed.
  - code_owner_approvals_reset_on_push: The project has enabled Selective code owner removals,
    and Code Owner approvals were reset due to changes in files matching CODEOWNERS rules.
- object_attributes.action: For approval reset events, the value is:
  - unapproved when the merge request changes from approved to not approved.
  - unapproval when an approval is removed without changing the overall approval status.

Other approval reset scenarios do not trigger webhooks.

The following example shows a system-initiated event (partial payload):

```json
{
  "object_kind": "merge_request",
  "event_type": "merge_request",
  "object_attributes": {
    "action": "unapproved",
    "system": true,
    "system_action": "approvals_reset_on_push"
  }
}
```

## Reviewer state tracking

The reviewers array in merge request webhook payloads includes a state field for each reviewer. The state field indicates the current review state of the reviewer:

- unreviewed: Reviewer has not yet reviewed the merge request
- review_started: Reviewer has started their review but not completed it
- reviewed: Reviewer has completed their review
- requested_changes: Reviewer has requested changes to be made
- approved: Reviewer has approved the merge request
- unapproved: Reviewer had previously approved but their approval was removed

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

When a reviewer is re-requested for a merge request, a webhook is triggered with action: "update" containing enhanced information in the changes object. The changes payload includes:

- Previous state (first array): Shows the reviewer's state before the re-request, with re_requested: false
- Current state (second array): Shows the reviewer's updated state after the re-request, with re_requested: true for re-requested reviewers
- State transitions: Demonstrates how the reviewer's state changed (for example, from approved to unreviewed)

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
