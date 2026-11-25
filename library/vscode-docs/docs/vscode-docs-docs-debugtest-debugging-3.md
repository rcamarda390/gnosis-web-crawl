---
title: "Debug code with Visual Studio Code: Breakpoint types"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Debug code with Visual Studio Code: Breakpoint types."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging-4.md
---

# Debug code with Visual Studio Code

> Source: https://code.visualstudio.com/docs/debugtest/debugging.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Debug code with Visual Studio Code: Breakpoint types.

## Breakpoint types

Debugger extensions determine which breakpoint types and conditions they support.

#### Conditional breakpoints

A conditional breakpoint pauses execution only when a specified condition is met. You can use:

* Expression condition: pause when an expression evaluates to true.
* Hit count: pause after the breakpoint is reached a specified number of times. Supported syntax varies by debugger.
* Wait for breakpoint: activate the breakpoint after another breakpoint is hit. This creates a triggered breakpoint.

To add a conditional breakpoint:

1. Open the editor margin context menu and select Add Conditional Breakpoint, or run Debug: Add Conditional Breakpoint from the Command Palette (kb(workbench.action.showCommands)).

1. Select the condition type.

1. Enter the expression, hit count, or breakpoint that activates it, and then press kbstyle(Enter).

To add or change a condition on an existing breakpoint, open the breakpoint context menu and select Edit Breakpoint. You can also select the pencil icon for the breakpoint in the BREAKPOINTS section.

#### Triggered breakpoints

A triggered breakpoint is enabled after another breakpoint is hit. Use one when a failure occurs only after a specific code path or application state.

To create one, open the editor margin context menu, select Add Triggered Breakpoint, and then select the breakpoint that activates it.

<video src="images/debugging/debug-triggered-breakpoint.mp4" title="Video showing a triggered breakpoint becoming active after another breakpoint is hit." autoplay loop controls muted></video>

#### Inline breakpoints

An inline breakpoint pauses at a specific column. This is useful for a line that contains multiple statements, such as minified code.

To set an inline breakpoint, use kb(editor.debug.action.toggleInlineBreakpoint) or the editor context menu during a debugging session. Inline breakpoints can also have conditions.

#### Function breakpoints

## Breakpoint types (cont. 1)

A function breakpoint pauses when execution enters a function. This is useful when you know the function name but do not have its source code open.

To create one, select the + button in the BREAKPOINTS section and enter the function name. Function breakpoints appear as red triangles.

#### Data breakpoints

A data breakpoint pauses when the value of a variable changes, is read, or is accessed. The available options depend on the debugger.

To create one, open the context menu for a variable in the VARIABLES section and select an available Break on action. Data breakpoints appear as red hexagons.

#### Logpoints

A logpoint writes a message to the Debug Console without pausing execution. Use logpoints to inspect values without adding logging statements to your source code.

To add a logpoint, open the editor margin context menu and select Add Logpoint, or run Debug: Add Logpoint from the Command Palette (kb(workbench.action.showCommands)). Enter plain text and include expressions in curly braces, such as User ID: {user.id}.

Logpoints appear as diamond-shaped icons. You can add conditions and hit counts to them. To toggle logpoints with the middle mouse button in the editor margin, configure the setting(debug.gutterMiddleClickAction) setting.

> [!NOTE]
> Logpoints are available only when the debugger extension implements them.
