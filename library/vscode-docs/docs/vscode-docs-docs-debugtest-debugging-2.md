---
title: "Debug code with Visual Studio Code: Run and Debug view"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Debug code with Visual Studio Code: Run and Debug view."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging-3.md
---

# Debug code with Visual Studio Code

> Source: https://code.visualstudio.com/docs/debugtest/debugging.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Debug code with Visual Studio Code: Run and Debug view.

## Run and Debug view

The selected stack frame determines which variables and expressions are available:

* VARIABLES shows local and global variables for the selected stack frame. To modify a value during the session, open the variable context menu and select Set Value (kb(debug.setVariable)).

* WATCH evaluates expressions whenever the debugger pauses. Select + in WATCH and enter an expression to track it across pauses.

* CALL STACK shows the active function calls. Select a stack frame to inspect its source location and variables.

To filter variables by name or value, focus the VARIABLES section, use kb(list.find), and enter a search term.

You can also hover over an expression in the editor to inspect its current value. A variable assigned on the highlighted line doesn't have its new value until that line runs.

## Debug console REPL

The Debug Console shows debugger output and lets you evaluate expressions in the context of the selected stack frame. This interactive input is a REPL, or read-eval-print loop.

Open it with View: Debug Console (kb(workbench.debug.action.toggleRepl)). Enter an expression and press kbstyle(Enter). For multiline input, use kbstyle(Shift+Enter) between lines, and then press kbstyle(Enter) to evaluate the complete expression.

For example, in a JavaScript debugging session, enter an expression that uses variables from the selected stack frame:

```javascript
price * quantity
```

With price set to 10 and quantity set to 3, the Debug Console returns 30. This expression calculates a value without changing your source code.

The Debug Console is different from the integrated terminal, where you run shell commands or provide input to your application. Program output appears in the console or terminal selected by the debug configuration.

> [!NOTE]
> Expression syntax and evaluation support depend on the debugger. To inspect variables in a function, pause in that function and select its stack frame. After the program exits, start a new debugging session to inspect its state again.

## Debug actions

The Debug toolbar appears when a debugging session starts. The available actions can vary by debugger.

| Action | Description |
|--------|-------------|
| Continue or Pause <br> kb(workbench.action.debug.continue) | Resume execution until the next breakpoint, or pause a running program. |
| Step Over <br> kb(workbench.action.debug.stepOver) | Run the current line without stepping into function calls on that line. |
| Step Into <br> kb(workbench.action.debug.stepInto) | Step into the function called on the current line. |
| Step Out <br> kb(workbench.action.debug.stepOut) | Finish the current function and pause in the calling function. |
| Restart <br> kb(workbench.action.debug.restart) | Stop and start the application again with the current debug configuration. |
| Stop <br> kb(workbench.action.debug.stop) | End the current debugging session. |

If you debug multiple targets, the toolbar also lets you select the active session.

> [!TIP]
> Use the setting(debug.toolBarLocation) setting to show the Debug toolbar as floating, docked in the Run and Debug view, or hidden.

## Breakpoints

A breakpoint pauses your application at a specific point so that you can inspect its state. Breakpoint behavior can vary by debugger and programming language.

## Setting breakpoints

To set or remove a breakpoint on the current line, select the editor margin or use kb(editor.debug.action.toggleBreakpoint).

The breakpoint icon indicates its state:

* A filled red circle indicates an enabled breakpoint.
* A filled gray circle indicates a disabled breakpoint.
* A hollow gray circle indicates that the debugger could not register the breakpoint. This might happen when the line has no executable code or the debugger does not support the source file.

Use the BREAKPOINTS section in the Run and Debug view to enable, disable, edit, or remove breakpoints. To group breakpoints by file in a tree, set setting(debug.breakpointsView.presentation) to tree.

To also show breakpoints in the editor overview ruler, turn on the setting(debug.showBreakpointsInOverviewRuler) setting.
