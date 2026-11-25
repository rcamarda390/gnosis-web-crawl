---
title: "Create and manage agent automations: Use a cron schedule"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/automations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Create and manage agent automations: Use a cron schedule."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-automations-7.md
---

# Create and manage agent automations

> Source: https://code.visualstudio.com/docs/agents/run/automations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Create and manage agent automations: Use a cron schedule.

## Use a cron schedule

Use a cron schedule when a preset doesn't fit, such as running twice each weekday or on the first day of each month. Cron schedules are not supported for cloud automations.

1. Create or edit a local automation and select Cron in Trigger.

1. Enter the expression in the five fields, or paste a complete five-field expression.

1. Review the schedule explanation and time zone shown in the form. An incomplete or invalid expression keeps Create or Save unavailable.

1. Select Create or Save. Keep Enabled cleared until you have reviewed the automation and checked its first run.

New cron schedules use your local time zone. When you edit an existing cron schedule, the form shows its saved time zone rather than replacing it.

After saving, the schedule remains Cron, even if its cadence matches a preset. To switch to a preset, select it explicitly in Trigger.

#### Cron expression syntax

Use exactly five fields, separated by spaces, in this order:

| Field | Accepted values |
|-------|-----------------|
| Minute | 0 through 59 |
| Hour | 0 through 23 |
| Day of month | 1 through 31 |
| Month | 1 through 12, or JAN through DEC |
| Day of week | 0 through 7, or SUN through SAT. Both 0 and 7 mean Sunday. |

Each field supports:

* * for every value.
* Comma-separated lists, such as 9,17.
* Ascending ranges, such as MON-FRI.
* Positive steps on * or a range, such as */30 or 0-59/15.

Steps from a single starting value, such as 5/15, aren't supported. Don't include a seconds field or aliases such as @daily.

| Expression | When it runs |
|------------|--------------|
| 0 9,17 * * MON-FRI | At 9:00 AM and 5:00 PM, Monday through Friday. |
| 0 9 1 * * | At 9:00 AM on the first day of each month. |
| */30 * * * * | At minutes 00 and 30 of every hour. |

## Use a cron schedule (cont. 1)

When both the day of month and day of week are restricted, either can match. The month field still applies to both. For example, 0 9 1 * MON runs at 9:00 AM on the first day of each month and on Mondays, not only when the first day is a Monday.

## Run on repository events

Instead of a schedule, a cloud automation can respond to events advertised by GitHub for your account and repository:

1. Create or edit a cloud automation and set Trigger to Issue or Pull Request, when available.

1. Choose the event or pull request events to respond to. For example, respond when an issue receives a label or a pull request review is submitted. Available events depend on GitHub's trigger catalog.

1. Expand Advanced to configure the filters available for the selected event. The fields, allowed values, and required fields depend on GitHub's trigger catalog.

    | Field | Use it to |
    |-------|-----------|
    | Query | Limit which issues or pull requests match. |
    | Comment text | Filter by text in the triggering comment. |
    | Labels added | Match labels added to an issue or pull request. |
    | Assignees | Filter by assignees associated with the event. |
    | Changed paths | Limit triggering to matching file paths in a pull request. |
    | Review states | Filter by pull request review states. |

1. Under Trigger activity, select Include activity from users without write access to this repository to let these users trigger runs. Clear it to restrict triggers to users with write access. Repository settings can keep this option cleared and unavailable, with Disabled by your repository settings shown. Review the security considerations before including activity from users without write access.

1. Review the prompt and allowed tools for the selected event, then save the automation with Enabled selected.

Test with a controlled event in a repository where you can safely inspect the outcome. Event-triggered automations don't show Run now. To test the prompt manually first, create a separate automation with a Manual trigger.

## Run on repository events (cont. 1)

If an existing automation uses triggers or fields that the editor doesn't support, those trigger controls are read-only. Other supported changes preserve the triggers. Use Open on GitHub to manage the unsupported trigger configuration.
