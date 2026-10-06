---
title: "Webhook events: Deployment approval and rejection events"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhook_events
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Webhook events: Deployment approval and rejection events."
relates_to: ["gitlab-user-project-integrations-webhook-events", "gitlab-user-project-integrations-webhook-events-19", "gitlab-user-project-integrations-webhook-events-21"]
---

# Webhook events

> Source: https://docs.gitlab.com/user/project/integrations/webhook_events · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Webhook events: Deployment approval and rejection events.

## Deployment approval and rejection events

{{< details >}}

- Tier: Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

{{< /details >}}

{{< history >}}

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/441402) in GitLab 19.3.

{{< /history >}}

A deployment to a [protected environment](../../../ci/environments/deployment_approvals.md)
that requires approvals fires a Deployment webhook each time an approver
approves or rejects the deployment. The payload keeps the same
`object_kind` as other deployment events and adds approval-specific fields:

- `status` is `approved` or `rejected` and reflects the approval action.
- `status_changed_at` is the time the approval was recorded, in ISO 8601 format.
- `approver` is the user who recorded the approval or rejection. The `approver.email`
  field is `[REDACTED]` if the approver has not made their email public.
- `approval` describes the approval, including the protected environment rule that authorized it. The
  `approval.approval_rule.access_level_description` field is the human-readable label for the rule.
  - For role-based rules, the field is a locale-independent label such as `"Maintainers"`.
  - For user-scoped or group-scoped rules, it is the user's or group's display name (a user-controlled
    string). Receivers should treat this field as untrusted display text and use `user_id`, `group_id`,
    and `access_level` for machine-readable routing.

The `approver` and `approval` fields are specific to approval and rejection events
and are not present in other deployment lifecycle events. Receivers can identify
approval events by the value of `status` or by the presence of these fields.

Payload example:

## Deployment approval and rejection events (cont. 1)

```json
{
  "object_kind": "deployment",
  "status": "approved",
  "status_changed_at": "2026-05-08T10:30:00.000Z",
  "deployment_id": 15,
  "deployable_id": 796,
  "deployable_url": "http://10.126.0.2:3000/root/test-deployment-webhooks/-/jobs/796",
  "environment": "production",
  "environment_tier": "production",
  "environment_slug": "production",
  "environment_external_url": "https://production.example.com",
  "project": {
    "id": 30,
    "name": "test-deployment-webhooks",
    "web_url": "http://10.126.0.2:3000/root/test-deployment-webhooks",
    "path_with_namespace": "root/test-deployment-webhooks"
  },
  "short_sha": "279484c0",
  "user": {
    "id": 1,
    "name": "Administrator",
    "username": "root",
    "avatar_url": "https://www.gravatar.com/avatar/e64c7d89f26bd1972efa854d13d7dd61?s=80&d=identicon",
    "email": "admin@example.com"
  },
  "user_url": "http://10.126.0.2:3000/root",
  "commit_url": "http://10.126.0.2:3000/root/test-deployment-webhooks/-/commit/279484c09fbe69ededfced8c1bb6e6d24616b468",
  "commit_title": "Add new file",
  "approver": {
    "id": 5,
    "name": "Ops Lead",
    "username": "ops_lead",
    "avatar_url": "https://www.gravatar.com/avatar/abcdef1234567890?s=80&d=identicon",
    "email": "ops@example.com"
  },
  "approval": {
    "id": 42,
    "status": "approved",
    "comment": "LGTM",
    "created_at": "2026-05-08T10:30:00.000Z",
    "approval_rule": {
      "id": 7,
      "user_id": null,
      "group_id": null,
      "access_level": 40,
      "access_level_description": "Maintainers",
      "required_approvals": 2,
      "group_inheritance_type": 0
    }
  }
}
```

For a rejection, `status` and `approval.status` are both `rejected`.
The `approval.approval_rule` value is `null` when the protected environment
does not use approval rules.

#### Event sequence around rejection and full approval
