---
title: "Flask Tutorial in Visual Studio Code: Run the app in the debugger (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/tutorial-flask.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Flask Tutorial in Visual Studio Code: Run the app in the debugger (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-flask.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-flask-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-flask-6.md
---

# Flask Tutorial in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/tutorial-flask.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Flask Tutorial in Visual Studio Code: Run the app in the debugger (cont. 2).

## Run the app in the debugger (cont. 2)

1. Select the link and VS Code will prompt for a debug configuration. Select Flask from the dropdown and VS Code will populate a new launch.json file with a Flask run configuration. The launch.json file contains a number of debugging configurations, each of which is a separate JSON object within the configuration array.

1. Scroll down to and examine the configuration, which is named "Python: Flask". This configuration contains "module": "flask",, which tells VS Code to run Python with -m flask when it starts the debugger. It also defines the FLASK_APP environment variable in the env property to identify the startup file, which is app.py by default, but allows you to easily specify a different file. If you want to change the host and/or port, you can use the args array.

    ```json
    {
        "name": "Python Debugger: Flask",
        "type": "debugpy",
        "request": "launch",
        "module": "flask",
        "env": {
            "FLASK_APP": "app.py",
            "FLASK_DEBUG": "1"
        },
        "args": [
            "run",
            "--no-debugger",
            "--no-reload"
        ],
        "jinja": true,
        "justMyCode": true
    },
    ```

    > Note: If the env entry in your configuration contains "FLASK_APP": "${workspaceFolder}/app.py", change it to "FLASK_APP": "app.py" as shown above. Otherwise you may encounter error messages like "Cannot import module C" where C is the drive letter where your project folder resides.

    > Note: Once launch.json is created, an Add Configuration button appears in the editor. That button displays a list of additional configurations to add to the beginning of the configuration list. (The Run > Add Configuration menu command does the same action.).

1. Save launch.json (kb(workbench.action.files.save)). In the debug configuration dropdown list select the Python: Flask configuration.

Flask tutorial: selecting the Flask debugging configuration

## Run the app in the debugger (cont. 3)

1. Start the debugger by selecting the Run > Start Debugging menu command, or selecting the green Start Debugging arrow next to the list (kb(workbench.action.debug.continue)):

Flask tutorial: start debugging/continue arrow on the debug toolbar

    Observe that the status bar changes color to indicate debugging:

Flask tutorial: appearance of the debugging status bar

    A debugging toolbar (shown below) also appears in VS Code containing commands in the following order: Pause (or Continue, kb(workbench.action.debug.continue)), Step Over (kb(workbench.action.debug.stepOver)), Step Into (kb(workbench.action.debug.stepInto)), Step Out (kb(workbench.action.debug.stepOut)), Restart (kb(workbench.action.debug.restart)), and Stop (kb(workbench.action.debug.stop)). See [VS Code debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) for a description of each command.

Flask tutorial: the VS Code debug toolbar

1. Output appears in a "Python Debug Console" terminal. kbstyle(Ctrl+click) the http://127.0.0.1:5000/ link in that terminal to open a browser to that URL. In the browser's address bar, navigate to http://127.0.0.1:5000/hello/VSCode. Before the page renders, VS Code pauses the program at the breakpoint you set. The small yellow arrow on the breakpoint indicates that it's the next line of code to run.

Flask tutorial: VS Code paused at a breakpoint

1. Use Step Over to run the now = datetime.now() statement.
