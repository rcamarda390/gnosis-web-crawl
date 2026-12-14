---
title: "Messages, tasks, and events: Read artifacts"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/agent-gateway/messages-and-tasks.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Messages, tasks, and events: Read artifacts."
relates_to:
  - by-subject/bifrost/features/bifrost-features-agent-gateway-messages-and-tasks.md
  - by-subject/bifrost/features/bifrost-features-agent-gateway-messages-and-tasks-2.md
---

# Messages, tasks, and events

> Source: https://docs.getbifrost.ai/features/agent-gateway/messages-and-tasks.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Messages, tasks, and events: Read artifacts.

## Read artifacts

Artifacts are the agent's outputs. One task can produce several, such as a report and a spreadsheet. Each can contain text, files, or structured data, plus a name, description, and metadata.

In Agent Logs, open the conversation or event payload to inspect the parts. File parts can contain inline bytes or an external URL. The dashboard renders supported media and provides file actions where available. Inspect the payload when you need the MIME type, filename, URI, or metadata.

An artifact update can append to an existing artifact. Several stream events do not necessarily mean several separate files.

In a task response, read result.task.artifacts[].parts[]. A text part has text; a file part includes its MIME type and either inline bytes or a URI. In a stream, use artifactUpdate.artifact.artifactId to match updates to the same artifact and its append flag to distinguish appended output from replacement output.

> [accordion] See a travel task's report and files
>
> We sent our travel agent a request for a three-day Lisbon itinerary. After it completed, we opened its operation in Agent Logs and selected Conversation. The screenshot shows the returned lisbon-itinerary.txt and image artifacts for individual days. Each artifact has a name and description; Download saves the itinerary, and Metadata reveals the image's additional fields.
>
> A completed travel task with an itinerary download and visual artifacts

## Read artifacts (cont. 1)

> [accordion] Which operations appear in Agent Logs?
>
> A2A operations appear under their protocol names:
>
> | Operation | What it records |
> | - | - |
> | GetAgentCard, GetExtendedAgentCard | Public or authenticated discovery. |
> | SendMessage, SendStreamingMessage | A new message and the returned result or stream. |
> | GetTask, ListTasks | Reading agent-owned task state. |
> | CancelTask | Asking the agent to cancel work. |
> | SubscribeToTask | Receiving further events for an existing task. |
> | Push configuration create, get, list, delete | Managing where task updates should go. |
>
> Bifrost also records these gateway-specific push relay events. These labels are not A2A methods:
>
> | Bifrost log event | What it records |
> | - | - |
> | push_notification | An update received from the agent. |
> | push_delivery | An attempt to deliver that update to the client. |
>
> Events have their own type, sequence, and available IDs. Some operations do not have a task or context ID, such as initial card discovery. They remain visible as individual operations.
>
> Use CancelTask to ask the agent to stop work. DeleteTaskPushNotificationConfig removes a task's callback configuration.

Next, [Connect model and tool calls](by-subject/bifrost/features/bifrost-features-agent-gateway-integrating-your-agent.md) to preserve caller attribution and correlate the agent's work.
