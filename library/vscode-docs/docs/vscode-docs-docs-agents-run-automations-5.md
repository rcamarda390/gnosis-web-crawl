---
title: "Create and manage agent automations: Set a recurring schedule"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/automations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Create and manage agent automations: Set a recurring schedule."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations-6.md
---

# Create and manage agent automations

> Source: https://code.visualstudio.com/docs/agents/run/automations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Create and manage agent automations: Set a recurring schedule.

## Set a recurring schedule

After checking the first run, select the automation's name to edit it. Choose a schedule from Trigger, keep Enabled selected, and select Save.

| Schedule | When it runs |
|---|---|
| Manual | Only when you select Run now. |
| Hourly (local only) | Every hour. |
| Daily | At the selected Time each day. |
| Weekly | At the selected Time on the selected Day of week. |
| Cron (local only) | A custom schedule defined by a five-field cron expression. |

Daily and weekly times are displayed in your local time zone. Cloud schedules are stored in UTC. Review the saved time when your local UTC offset changes, such as after a daylight saving time change.

Cloud automations support Manual, Daily, and Weekly triggers. For daily and weekly cloud schedules, select a time with minutes set to 00, 15, 30, or 45.

For local automations, keep these execution requirements in mind:

* Keep the machine that runs the automation awake and its agent available. Agent Host-backed schedules require a running Agent Host process. Other schedules require a running VS Code window. Don't assume that local automations continue after you quit the application.
* After an interruption, a missed schedule can trigger a catch-up run. Don't rely on every missed occurrence being replayed.
* An automation runs one session at a time. Another scheduled occurrence doesn't start a parallel run of the same automation.

Cloud schedules run on GitHub rather than through your local scheduler. You can close the Agents window or turn off your computer without stopping the schedule.

## Set an end date

Set an end date for temporary work, such as a daily release summary that should run for two weeks. End dates are supported for automations on local or [remote Agent Hosts](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-remote-agent-sessions.md), but not GitHub cloud automations.

1. Create or edit an automation, and expand Advanced Settings.

1. Under Disables after, select Days, Weeks, or Months, and enter a positive whole number.

1. Review the estimated end date and time, and then select Create or Save.

The duration is converted to a fixed end date when you save, using your local calendar. Reopening the form or editing unrelated fields doesn't extend it. Changing the duration calculates a new end date from the time you save.

When the end date is reached, the automation disables future scheduled runs, including catch-up runs. It doesn't stop an active run or prevent you from selecting Run now.

To remove the end date, select Never under Disables after and save, or select More Actions > Remove end date on the automation card. Removing the end date doesn't re-enable a disabled automation.

To resume scheduled runs, set a future end date or remove it, and then enable the automation. If you enable an expired automation from its card, Remove expiration and enable removes the cutoff and resumes scheduling without an end date.
