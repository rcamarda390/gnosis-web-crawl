---
title: "Contribution Points: Completion events"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/contribution-points.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Contribution Points: Completion events."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-24.md
---

# Contribution Points

> Source: https://code.visualstudio.com/api/references/contribution-points.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Contribution Points: Completion events.

## Completion events

By default, if no completionEvents events are provided, the step will be checked off when any of its buttons are clicked, or if the step has no buttons, when it is opened. If finer control is required, a list of completionEvents can be provided.

Available completion events include:

- onCommand:myCommand.id: Check off step when a command has been run.
- onSettingChanged:mySetting.id: Check off step once the given setting has been modified.
- onContext:contextKeyExpression: Check off step when a context key expression evaluates true.
- extensionInstalled:myExt.id: Check off step if the given extension is installed.
- onView:myView.id: Check off step once a given view becomes visible.
- onLink:https://...: Check off step once a given link has been opened via a Walkthrough.

Once a step has been checked off, it will remain checked off until the user explicitly unchecks the step or resets their progress (via the Getting Started: Reset Progress command).
