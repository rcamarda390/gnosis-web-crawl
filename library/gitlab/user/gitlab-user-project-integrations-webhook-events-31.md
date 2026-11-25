---
title: "Webhook events: GitLab Duo flow events (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhook_events
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Webhook events: GitLab Duo flow events (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-30.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-32.md
---

# Webhook events

> Source: https://docs.gitlab.com/user/project/integrations/webhook_events · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webhook events: GitLab Duo flow events (cont. 1).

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
| activity         | string  | The agent's most recent message, in Markdown. Truncated to 1,500 characters. Present only for flow.progress. Omitted until the agent writes a message. |
| client_reference | string  | Value of the client_reference attribute from the request that triggered the flow. Omitted when the request did not set it. |
| error            | object  | Reason the flow failed. Present only for flow.failed. Contains only reason. |
| error.reason     | string  | Machine-readable failure reason. flow_failed when the flow itself failed, or no_response when the flow finished without a final message. A no_response event has a workflow.status of finished. |
| event            | string  | Event name. One of flow.started, flow.progress, flow.completed, or flow.failed. |
| event_id         | string  | ID of the event. Repeated when GitLab retries a delivery. Use it to ignore an event you have already processed. GitLab does not retry flow.progress, so every flow.progress event has a new ID. |
| object_kind      | string  | Always duo_workflow. |
| plan             | array   | The agent's to-do list, in the order the agent wrote it. Limited to 20 items. Present only for flow.progress. Omitted until the agent writes a to-do list. |
| plan[].description | string | Description of the to-do item. Truncated to 200 characters. |
| plan[].status    | string  | Status of the to-do item. One of pending, in_progress, completed, or cancelled. |
| project          | object  | Project the flow ran in. Omitted for flow.progress, and for a flow that ran in a group. |
| result           | object  | Final output of the flow. Present only for flow.completed. |
| result.message   | string  | Final message from the agent. |
| user             | object  | User who triggered the flow. Omitted for flow.progress. |
| version          | string  | Version of the payload structure. Always 1. |
