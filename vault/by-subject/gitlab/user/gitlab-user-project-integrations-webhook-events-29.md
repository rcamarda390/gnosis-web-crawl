---
title: "Webhook events: GitLab Duo flow events (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhook_events
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Webhook events: GitLab Duo flow events (cont. 1)."
relates_to: ["gitlab-user-project-integrations-webhook-events", "gitlab-user-project-integrations-webhook-events-28"]
---

# Webhook events

> Source: https://docs.gitlab.com/user/project/integrations/webhook_events · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Webhook events: GitLab Duo flow events (cont. 1).

## GitLab Duo flow events (cont. 1)

```json
{
  "object_kind": "duo_workflow",
  "version": "1",
  "event": "flow.completed",
  "event_id": "f5e5f430-f57b-4e6e-9fac-d9128cd7232f",
  "client_reference": "run-abc123",
  "result": {
    "message": "I corrected the indentation in .gitlab-ci.yml and pushed the change."
  },
  "project": {
    "id": 5,
    "name": "Flight",
    "description": "Example project",
    "web_url": "https://gitlab.example.com/flightjs/Flight",
    "avatar_url": null,
    "git_ssh_url": "git@gitlab.example.com:flightjs/Flight.git",
    "git_http_url": "https://gitlab.example.com/flightjs/Flight.git",
    "namespace": "Flightjs",
    "visibility_level": 20,
    "path_with_namespace": "flightjs/Flight",
    "default_branch": "main",
    "ci_config_path": null,
    "homepage": "https://gitlab.example.com/flightjs/Flight",
    "url": "git@gitlab.example.com:flightjs/Flight.git",
    "ssh_url": "git@gitlab.example.com:flightjs/Flight.git",
    "http_url": "https://gitlab.example.com/flightjs/Flight.git"
  },
  "user": {
    "id": 1,
    "name": "Sidney Jones",
    "username": "sidney_jones",
    "avatar_url": "https://gitlab.example.com/uploads/-/system/user/avatar/1/avatar.png",
    "email": "[REDACTED]"
  },
  "workflow": {
    "id": 1,
    "status": "finished",
    "web_url": "https://gitlab.example.com/flightjs/Flight/-/automate/agent-sessions/1"
  }
}
```

Payload attributes:

## GitLab Duo flow events (cont. 2)

| Attribute          | Type    | Description |
|--------------------|---------|-------------|
| `client_reference` | string  | Value of the `client_reference` attribute from the request that triggered the flow. Omitted when the request did not set it. |
| `error`            | object  | Reason the flow failed. Present only for `flow.failed`. Contains only `reason`. |
| `error.reason`     | string  | Machine-readable failure reason. `flow_failed` when the flow itself failed, or `no_response` when the flow finished without a final message. A `no_response` event has a `workflow.status` of `finished`. |
| `event`            | string  | Event name. One of `flow.started`, `flow.completed`, or `flow.failed`. |
| `event_id`         | string  | ID of the event. Repeated when GitLab retries a delivery. Use it to ignore an event you have already processed. |
| `object_kind`      | string  | Always `duo_workflow`. |
| `project`          | object  | Project the flow ran in. Omitted for a flow that ran in a group. |
| `result`           | object  | Final output of the flow. Present only for `flow.completed`. |
| `result.message`   | string  | Final message from the agent. |
| `user`             | object  | User who triggered the flow. |
| `version`          | string  | Version of the payload structure. Always `1`. |
| `workflow`         | object  | The flow. |
| `workflow.id`      | integer | ID of the flow. |
| `workflow.status`  | string  | Status of the flow when GitLab sent the event. |
| `workflow.web_url` | string  | URL of the flow session in GitLab. Omitted for a flow that ran in a group. |

GitLab omits a top-level attribute that has no value rather than sending it as `null`.
Attributes nested in the `project` and `user` objects can be `null`.

A `flow.failed` payload carries an `error` object instead of a `result` object.
The following example shows only the attributes that differ from `flow.completed`.
GitLab also sends `project` and `user`:

## GitLab Duo flow events (cont. 3)

```json
{
  "object_kind": "duo_workflow",
  "version": "1",
  "event": "flow.failed",
  "event_id": "02affd2d-2cba-4033-917d-ec22d5dc4b38",
  "client_reference": "run-abc123",
  "error": {
    "reason": "flow_failed"
  },
  "workflow": {
    "id": 1,
    "status": "failed",
    "web_url": "https://gitlab.example.com/flightjs/Flight/-/automate/agent-sessions/1"
  }
}
```

For the delivery guarantees for these events, see
[webhook callbacks](../../duo_agent_platform/flows/webhook_callbacks.md#handling-callbacks-in-your-endpoint).
