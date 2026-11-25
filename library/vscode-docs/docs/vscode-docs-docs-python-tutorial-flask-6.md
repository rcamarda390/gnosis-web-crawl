---
title: "Flask Tutorial in Visual Studio Code: Run the app in the debugger (cont. 4)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/tutorial-flask.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Flask Tutorial in Visual Studio Code: Run the app in the debugger (cont. 4)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-flask.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-flask-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-flask-7.md
---

# Flask Tutorial in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/tutorial-flask.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Flask Tutorial in Visual Studio Code: Run the app in the debugger (cont. 4).

## Run the app in the debugger (cont. 4)

1. On the left side of the VS Code window, you see a Variables pane that shows local variables, such as now, as well as arguments, such as name. Below that are panes for Watch, Call Stack, and Breakpoints (see [VS Code debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) for details). In the Locals section, try expanding different values. You can also double-click values (or use kb(debug.setVariable)) to modify them. Changing variables such as now, however, can break the program. Developers typically make changes only to correct values when the code didn't produce the right value to begin with.

Flask tutorial: local variables and arguments in VS Code during debugging

1. When a program is paused, the Debug Console panel (which is different from the "Python Debug Console" in the Terminal panel) lets you experiment with expressions and try out bits of code using the current state of the program. For example, once you've stepped over the line now = datetime.now(), you might experiment with different date/time formats. In the editor, select the code that reads now.strftime("%A, %d %B, %Y at %X"), then right-click and select Evaluate in Debug Console to send that code to the debug console, where it runs:

    ```bash
    now.strftime("%A, %d %B, %Y at %X")
    'Wednesday, 31 October, 2018 at 18:13:39'
    ```

    > Tip: The Debug Console also shows exceptions from within the app that may not appear in the terminal. For example, if you see a "Paused on exception" message in the Call Stack area of Run and Debug view, switch to the Debug Console to see the exception message.

1. Copy that line into the > prompt at the bottom of the debug console, and try changing the formatting:

    ```bash
    now.strftime("%a, %d %B, %Y at %X")
    'Wed, 31 October, 2018 at 18:13:39'
    now.strftime("%a, %d %b, %Y at %X")
    'Wed, 31 Oct, 2018 at 18:13:39'
    now.strftime("%a, %d %b, %y at %X")
    'Wed, 31 Oct, 18 at 18:13:39'
    ```

## Run the app in the debugger (cont. 5)

1. Step through a few more lines of code, if you'd like, then select Continue (kb(workbench.action.debug.continue)) to let the program run. The browser window shows the result:

Flask tutorial: result of the modified program

1. Change the line in the code to use different datetime format, for example now.strftime("%a, %d %b, %y at %X"), and then save the file. The Flask server will automatically reload, which means the changes will be applied without the need to restart the debugger. Refresh the page on the browser to see the update.

1. Close the browser and stop the debugger when you're finished. To stop the debugger, use the Stop toolbar button (the red square) or the Run > Stop Debugging command (kb(workbench.action.debug.stop)).

> Tip: To make it easier to repeatedly navigate to a specific URL like http://127.0.0.1:5000/hello/VSCode, output that URL using a print statement. The URL appears in the terminal where you can use kbstyle(Ctrl+click) to open it in a browser.

## Go to Definition and Peek Definition commands

During your work with Flask or any other library, you may want to examine the code in those libraries themselves. VS Code provides two convenient commands that navigate directly to the definitions of classes and other objects in any code:

- Go to Definition jumps from your code into the code that defines an object. For example, in app.py, right-click on the Flask class (in the line app = Flask(__name__)) and select Go to Definition (or use kb(editor.action.revealDefinition)), which navigates to the class definition in the Flask library.

- Peek Definition (kb(editor.action.peekDefinition), also on the right-click context menu), is similar, but displays the class definition directly in the editor (making space in the editor window to avoid obscuring any code). Press kbstyle(Escape) to close the Peek window or use the x in the upper right corner.

Flask tutorial: peek definition showing the Flask class inline
