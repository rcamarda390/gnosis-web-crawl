---
title: "Quickstart: debug your first application: 4. Inspect the calculation"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/quickstart.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Quickstart: debug your first application: 4. Inspect the calculation."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-quickstart.md
---

# Quickstart: debug your first application

> Source: https://code.visualstudio.com/docs/debugtest/quickstart.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Quickstart: debug your first application: 4. Inspect the calculation.

## 4. Inspect the calculation

1. In the Debug toolbar, select Step Over (kb(workbench.action.debug.stepOver)) once.

    The debugger runs the calculation and pauses on return total;. Hover over total in the editor or find it under VARIABLES. Its value is 13.

1. Select View > Debug Console. At the input prompt, enter the following expression and press kbstyle(Enter):

    ```javascript
    price * quantity
    ```

    The result is 30. The inputs are correct, but the code adds them instead of multiplying them. Evaluating this expression doesn't change the source file.

Screenshot showing the debugger paused on return total, Local total equal to 13, and price * quantity returning 30 in the Debug Console.

1. Select Continue (kb(workbench.action.debug.continue)) in the Debug toolbar to finish the program.

    The debugging session ends. Inspect variables and evaluate expressions while paused, before continuing to the end of the program.

## 5. Fix the bug

In app.js, replace the addition on line 2 with multiplication, and save the file:

```javascript
const total = price * quantity;
```

## 6. Verify the fix

1. Keep the breakpoint on line 2 and start debugging again with kb(workbench.action.debug.start).

1. When execution pauses, select Step Over once. Confirm that total is now 30 under VARIABLES.

1. Select Continue to finish the program.

1. In the terminal, run node app.js again. Confirm that the output is:

    ```text
    Total: 30
    ```

You reproduced the problem, inspected the calculation, identified its cause, and verified the fix. Select the red breakpoint circle to remove it when you're finished.

## Troubleshooting

* Node.js isn't found: confirm that node --version works in a new terminal in VS Code. The built-in debugger doesn't install the Node.js runtime.
* The program runs without pausing: confirm that app.js is the active editor, the breakpoint is on line 2, and you used Start Debugging, not Run Without Debugging or node app.js in a regular terminal.
* The breakpoint is hollow or unavailable: hover over it to read the debugger's message. Save app.js and confirm that you selected Node.js.
* The Debug Console can't find a variable: pause inside calculateTotal and select that function's frame in CALL STACK. After the program exits, start debugging again before inspecting its variables.

## Next steps

* [Debug your own code](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) with the runtime and debugger for your language.
* [Explore debugging tools](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md), including watches, the call stack, and conditional breakpoints.
* [Create a reusable debug configuration](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging-configuration.md) when your application needs arguments, environment variables, or a different entry point.
