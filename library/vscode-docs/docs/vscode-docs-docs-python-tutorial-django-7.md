---
title: "Django Tutorial in Visual Studio Code: Explore the debugger (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/tutorial-django.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Django Tutorial in Visual Studio Code: Explore the debugger (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-django.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-django-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-django-8.md
---

# Django Tutorial in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/tutorial-django.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Django Tutorial in Visual Studio Code: Explore the debugger (cont. 2).

## Explore the debugger (cont. 2)

Django tutorial: start debugging/continue arrow on the debug toolbar

    Observe that the status bar changes color to indicate debugging:

Django tutorial: appearance of the debugging status bar

    A debugging toolbar (shown below) also appears in VS Code containing commands in the following order: Pause (or Continue, kb(workbench.action.debug.continue)), Step Over (kb(workbench.action.debug.stepOver)), Step Into (kb(workbench.action.debug.stepInto)), Step Out (kb(workbench.action.debug.stepOut)), Restart (kb(workbench.action.debug.restart)), and Stop (kb(workbench.action.debug.stop)). See [VS Code debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) for a description of each command.

Django tutorial: the VS Code debug toolbar

1. Output appears in a "Python Debug Console" terminal. Open a browser and navigate to http://127.0.0.1:8000/hello/VSCode. Before the page renders, VS Code pauses the program at the breakpoint you set. The small yellow arrow on the breakpoint indicates that it's the next line of code to run.

Django tutorial: VS Code paused at a breakpoint

1. Use Step Over to run the now = datetime.now() statement.

1. On the left side of the VS Code window, you see a Variables pane that shows local variables, such as now, as well as arguments, such as name. Below that are panes for Watch, Call Stack, and Breakpoints (see [VS Code debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) for details). In the Locals section, try expanding different values. You can also double-click values (or use kb(debug.setVariable)) to modify them. Changing variables such as now, however, can break the program. Developers typically make changes only to correct values when the code didn't produce the right value to begin with.

Django tutorial: local variables and arguments in VS Code during debugging

## Explore the debugger (cont. 3)

1. When a program is paused, the Debug Console panel (which is different from the "Python Debug Console" in the Terminal panel) lets you experiment with expressions and try out bits of code using the current state of the program. For example, once you've stepped over the line now = datetime.now(), you might experiment with different date/time formats. In the editor, select the code that reads now.strftime("%A, %d %B, %Y at %X"), then right-click and select Debug: Evaluate to send that code to the debug console, where it runs:

    ```bash
    now.strftime("%A, %d %B, %Y at %X")
    'Friday, 07 September, 2018 at 07:46:32'
    ```

    > Tip: The Debug Console also shows exceptions from within the app that may not appear in the terminal. For example, if you see a "Paused on exception" message in the Call Stack area of Run and Debug view, switch to the Debug Console to see the exception message.

1. Copy that line into the > prompt at the bottom of the debug console, and try changing the formatting:

    ```bash
    now.strftime("%A, %d %B, %Y at %X")
    'Tuesday, 13 June, 2023 at 18:03:19'
    now.strftime("%a, %d %b, %Y at %X")
    'Tue, 13 Jun, 2023 at 18:03:19'
    now.strftime("%a, %d %b, %y at %X")
    'Tue, 13 Jun, 23 at 18:03:19'
    ```

1. Step through a few more lines of code, if you'd like, then select Continue (kb(workbench.action.debug.continue)) to let the program run. The browser window shows the result:

Django tutorial: result of the modified program

1. Change the line in the code to use different datetime format, for example now.strftime("%a, %d %b, %y at %X"), and then save the file. The Django server will automatically reload, which means the changes will be applied without the need to restart the debugger. Refresh the page on the browser to see the update.
