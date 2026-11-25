---
title: "Use the Agents window: Save and resume drafts"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agents-window.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use the Agents window: Save and resume drafts."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agents-window-4.md
---

# Use the Agents window

> Source: https://code.visualstudio.com/docs/agents/run/agents-window.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use the Agents window: Save and resume drafts.

## Save and resume drafts

feature(agents-window-drafts)

Prepare requests for several tasks and return to them when you're ready to send them. In the Agents window, drafts save unsent New Session requests without starting an agent session.

1. Open Settings (kb(workbench.action.openSettings)) and enable setting(sessions.drafts.enabled). The setting is off by default.

1. Select New Session and compose a request, including any context attachments and session options.

1. Navigate to another conversation. When the new-session input is no longer visible, the request is saved in Drafts in the sidebar.

1. Select Resume Draft beside a saved draft, or Open Draft in the notification. Review or edit the request, then send it when you're ready.

Each draft keeps its text, attachments, inline references, workspace, agent, model, and configuration. Saved drafts remain available after restarting the window. To save a new draft, navigate away from the input first. Restarting alone doesn't add it to Drafts.

The draft is removed from the list after the request is accepted. To discard one without sending it, select Delete Draft.

Turning off setting(sessions.drafts.enabled) hides saved drafts and stops saving new ones, but doesn't delete them. Turn it back on to access them again.

## Send a request later

feature(agents-window-send-later)

Use Send Later to start a new task or send a follow-up to an existing conversation at a future time. For tasks that repeat, [create an automation](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations.md) instead.

Enable setting(sessions.sendLater.enabled), which is off by default, and keep setting(chat.automations.enabled) enabled. Send Later currently only works on the local machine and not for remote agent sessions.

1. Compose a request in New Session or an existing conversation. For a new session, choose its workspace, agent, model, and other session options.

1. Open the Send dropdown and select Send Later.

1. Choose a preset, such as In 5 Minutes or Tomorrow Morning (9 AM the next day). Each preset shows its exact local send time.

    For a custom time, select Choose Date and Time, choose a future date and time, and select Schedule. The time dropdown uses 15-minute steps. Select Exact Time to choose a precise minute. Review the date, time, and time zone before scheduling.

A scheduled new-session request appears under Drafts. Use Preview to check its prompt, time, workspace, and model. A scheduled follow-up appears inside its original conversation, including a nested chat, rather than as a new sidebar draft.

At the scheduled time, a follow-up uses that conversation's current configuration. If the conversation is busy, the request joins its queue without interrupting or steering the active turn.

> [!NOTE]
> Keep your computer awake and the Agent Host running for on-time delivery. Scheduling doesn't wake a sleeping computer or start a stopped host. Pending requests survive window reloads, and a missed send catches up once when the host becomes available.

## Change or cancel a scheduled request

To update or manage a scheduled request, right-click a scheduled chat request and select an action.

| Action | Effect |
|---|---|
| Reschedule | Change the send time without changing the destination. |
| Send Now | Send immediately, or queue the request if its conversation is busy. It doesn't send again at the original time. |
| Edit | For an existing-chat request, change its text and send time, then select Save. |
| Cancel Schedule | Cancel delivery and retain the request content. For a new session, cancellation keeps an ordinary draft if saved drafts are enabled, or restores the content to the composer otherwise. |
| Edit as Draft | For a new-session request, cancel the schedule and reopen its content in the composer. |

Recovery doesn't overwrite other unsent input. If cancellation reports an uncertain outcome, check Automations before sending the request again.

Turning off setting(sessions.sendLater.enabled) doesn't cancel accepted schedules. Manage those requests in Automations.

> [!TIP]
> To view the list of scheduled requests, select the Scheduled Only filter option in the sessions list.
