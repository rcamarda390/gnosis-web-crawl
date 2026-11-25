---
title: "Flask Tutorial in Visual Studio Code: Run the app in the debugger"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/tutorial-flask.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Flask Tutorial in Visual Studio Code: Run the app in the debugger."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-flask.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-flask-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-flask-5.md
---

# Flask Tutorial in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/tutorial-flask.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Flask Tutorial in Visual Studio Code: Run the app in the debugger.

## Run the app in the debugger

Debugging gives you the opportunity to pause a running program on a particular line of code. When a program is paused, you can examine variables, run code in the Debug Console panel, and otherwise take advantage of the features described on [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging.md). Running the debugger also automatically saves any modified files before the debugging session begins.

Before you begin: Make sure you've stopped the running app at the end of the last section by using kbstyle(Ctrl+C) in the terminal. If you leave the app running in one terminal, it continues to own the port. As a result, when you run the app in the debugger using the same port, the original running app handles all the requests and you won't see any activity in the app being debugged and the program won't stop at breakpoints. In other words, if the debugger doesn't seem to be working, make sure that no other instance of the app is still running.

1. Replace the contents of app.py with the following code, which adds a second route and function that you can step through in the debugger:

    ```python
    import re
    from datetime import datetime

    from flask import Flask

    app = Flask(__name__)

    @app.route("/")
    def home():
        return "Hello, Flask!"

    @app.route("/hello/<name>")
    def hello_there(name):
        now = datetime.now()
        formatted_now = now.strftime("%A, %d %B, %Y at %X")

        # Filter the name argument to letters only using regular expressions. URL arguments
        # can contain arbitrary text, so we restrict to safe characters only.
        match_object = re.match("[a-zA-Z]+", name)

        if match_object:
            clean_name = match_object.group(0)
        else:
            clean_name = "Friend"

        content = "Hello there, " + clean_name + "! It's " + formatted_now
        return content
    ```

## Run the app in the debugger (cont. 1)

    The decorator used for the new URL route, /hello/<name>, defines an endpoint /hello/ that can accept any additional value. The identifier inside < and > in the route defines a variable that is passed to the function and can be used in your code.

    URL routes are case-sensitive. For example, the route /hello/<name> is distinct from /Hello/<name>. If you want the same function to handle both, use decorators for each variant.

    As described in the code comments, always filter arbitrary user-provided information to avoid various attacks on your app. In this case, the code filters the name argument to contain only letters, which avoids injection of control characters, HTML, and so forth. (When you use templates in the next section, Flask does automatic filtering and you won't need this code.)

1. Set a breakpoint at the first line of code in the hello_there function (now = datetime.now()) by doing any one of the following:
    - With the cursor on that line, press kb(editor.debug.action.toggleBreakpoint), or,
    - With the cursor on that line, select the Run > Toggle Breakpoint menu command, or,
    - Click directly in the margin to the left of the line number (a faded red dot appears when hovering there).

    The breakpoint appears as a red dot in the left margin:

Flask tutorial: a breakpoint set on the first line of the hello_there function

1. Switch to the Run and Debug view in VS Code (using the left-side activity bar or kb(workbench.view.debug)). You may see the message "To customize Run and Debug create a launch.json file". This means that you don't yet have a launch.json file containing debug configurations. VS Code can create that for you if you click on the create a launch.json file link:

Flask tutorial: initial view of the debug panel
