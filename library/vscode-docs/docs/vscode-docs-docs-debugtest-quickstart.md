---
title: "Quickstart: debug your first application"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/quickstart.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Quickstart: debug your first application."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-quickstart-2.md
---

# Quickstart: debug your first application

> Source: https://code.visualstudio.com/docs/debugtest/quickstart.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Quickstart: debug your first application.

Find out why a small program produces the wrong result by pausing it, inspecting its variables, and stepping through the code in Visual Studio Code. Then fix the bug and verify the result.

This quickstart uses a single JavaScript file and the built-in Node.js debugger. You don't need an existing project, additional extensions, packages, or a launch.json configuration.

If you already have an application to debug, see [start a debugging session](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) and choose the [setup for your language](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md).

## Prerequisites

* Install [Visual Studio Code](https://code.visualstudio.com/download).
* Install [Node.js](https://nodejs.org/en/download/), which runs the JavaScript example.

In VS Code, select Terminal > New Terminal and check that Node.js is available:

```bash
node --version
```

You should see a version number. If the command isn't found, restart VS Code after installing Node.js, then open a new terminal and try again.

## 1. Create a practice project

1. Create an empty folder named debugging-practice and open it with File > Open Folder.

    If prompted, trust the folder you created. Only trust other projects when you know their source. Learn about [Workspace Trust](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md).

1. In the Explorer view (kb(workbench.view.explorer)), create a file named app.js.

1. Add the following code and save the file (kb(workbench.action.files.save)):

    ```javascript
    function calculateTotal(price, quantity) {
        const total = price + quantity;
        return total;
    }

    const price = 10;
    const quantity = 3;
    const total = calculateTotal(price, quantity);
    console.log(`Total: ${total}`);
    ```

The program should calculate the cost of three items priced at 10 each. The expected total is 30, but the calculation contains a bug.

## 2. Reproduce the problem

1. Select Terminal > New Terminal. The terminal opens in your project folder.

1. Run the program:

    ```bash
    node app.js
    ```

    The output is:

    ```text
    Total: 13
    ```

Running the program shows the incorrect result. Next, use the debugger to inspect how the program calculates it.

## 3. Pause at a breakpoint

A breakpoint pauses the program before a line runs, so you can examine its state.

1. Return to the app.js editor and select the margin to the left of the line number beside const total = price + quantity; on line 2. A red circle marks the breakpoint.

    Alternatively, place the cursor on that line and press kb(editor.debug.action.toggleBreakpoint).

Screenshot showing a red breakpoint beside line 2 in app.js, with a red rectangle highlighting the editor margin.

1. Select Run > Start Debugging (kb(workbench.action.debug.start)). If prompted to choose a debugger, select Node.js.

1. Open the Run and Debug view (kb(workbench.view.debug)) if it isn't already visible.

Execution pauses on line 2. The current-line highlight indicates the line that runs next, not a line that has already run. Under VARIABLES, expand Local to find price with a value of 10 and quantity with a value of 3.

Screenshot showing the Run and Debug icon highlighted with a red rectangle, and Local variables beside app.js paused on line 2.
