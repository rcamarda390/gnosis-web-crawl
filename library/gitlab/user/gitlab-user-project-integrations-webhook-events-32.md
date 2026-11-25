---
title: "Webhook events: GitLab Duo flow events (cont. 3)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations/webhook_events
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Webhook events: GitLab Duo flow events (cont. 3)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-webhook-events-31.md
---

# Webhook events

> Source: https://docs.gitlab.com/user/project/integrations/webhook_events · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Webhook events: GitLab Duo flow events (cont. 3).

## GitLab Duo flow events (cont. 3)

| Attribute          | Type    | Description |
|--------------------|---------|-------------|
| workflow         | object  | The flow. |
| workflow.id      | integer | ID of the flow. |
| workflow.status  | string  | Status of the flow when GitLab sent the event. |
| workflow.web_url | string  | URL of the flow session in GitLab. Omitted for a flow that ran in a group. |

GitLab omits a top-level attribute that has no value rather than sending it as null.
Attributes nested in the project and user objects can be null.

A flow.failed payload carries an error object instead of a result object.
The following example shows only the attributes that differ from flow.completed.
GitLab also sends project and user:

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

## Progress events

While a flow runs, GitLab sends flow.progress events that show what the agent is working on.
Each event contains the full current state, not only the changes from the previous event:

- plan: The agent's complete to-do list.
- activity: The agent's most recent message.

To display progress, replace the previous state with the state from the latest event.

GitLab sends a progress event when the agent updates its to-do list or writes a message.
GitLab does not send an event for other agent activity, such as reading a file.
GitLab waits two seconds and combines all progress from that time into one event.
GitLab stops sending progress events when the flow finishes or fails.

Events might arrive out of order.
If a flow.progress event arrives after the flow.completed or flow.failed event for the same
flow, ignore the progress event.

A flow.progress payload contains plan and activity instead of a result or error object.
The following example shows a flow.progress payload:

```json
{
  "object_kind": "duo_workflow",
  "version": "1",
  "event": "flow.progress",
  "event_id": "7b1c9e2a-4f6d-4a2e-9c1d-3e5f7a9b0c1d",
  "client_reference": "run-abc123",
  "plan": [
    { "description": "Reproduce the failing pipeline", "status": "completed" },
    { "description": "Fix the syntax error in .gitlab-ci.yml", "status": "in_progress" }
  ],
  "activity": "The job fails because of an indentation error in `.gitlab-ci.yml`.",
  "workflow": {
    "id": 1,
    "status": "running",
    "web_url": "https://gitlab.example.com/flightjs/Flight/-/automate/agent-sessions/1"
  }
}
```

The agent writes the plan and the activity.
Both might include content that the agent read during the flow, such as code or command output.
Use only a webhook endpoint that you trust with this content.

For the delivery guarantees for these events, see
[webhook callbacks](https://docs.gitlab.com/user/duo_agent_platform/flows/webhook_callbacks.md#handling-callbacks-in-your-endpoint).
