---
title: "Python debugging in VS Code: Debugging specific app types"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python debugging in VS Code: Debugging specific app types."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging-8.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging-10.md
---

# Python debugging in VS Code

> Source: https://code.visualstudio.com/docs/python/debugging.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python debugging in VS Code: Debugging specific app types.

## Debugging specific app types

The configuration dropdown provides various different options for general app types:

| Configuration | Description |
| --- | --- |
| Attach | See Remote debugging in the previous section. |
| Django | Specifies "program": "${workspaceFolder}/manage.py", "args": ["runserver"]. Also adds "django": true to enable debugging of Django HTML templates. |
| Flask | See Flask debugging below. |
| Gevent | Adds "gevent": true to the standard integrated terminal configuration. |
| Pyramid | Removes program, adds "args": ["${workspaceFolder}/development.ini"], adds "jinja": true for enabling template debugging, and adds "pyramid": true to ensure that the program is launched with [the necessary pserve command](https://docs.pylonsproject.org/projects/pyramid/en/latest/narr/startup.html?highlight=pserve). |

Specific steps are also needed for remote debugging and Google App Engine. For details on debugging tests, see [Testing](by-subject/vscode-docs/docs/vscode-docs-docs-python-testing.md).

To debug an app that requires administrator privileges, use "console": "externalTerminal" and "sudo": "True".

## Flask debugging

```json
{
    "name": "Python Debugger: Flask",
    "type": "debugpy",
    "request": "launch",
    "module": "flask",
    "env": {
        "FLASK_APP": "app.py"
    },
    "args": [
        "run",
        "--no-debugger"
    ],
    "jinja": true
},
```

As you can see, this configuration specifies "env": {"FLASK_APP": "app.py"} and "args": ["run", "--no-debugger"]. The "module": "flask" property is used instead of program. (You may see "FLASK_APP": "${workspaceFolder}/app.py" in the env property, in which case modify the configuration to refer to only the filename. Otherwise, you may see "Cannot import module C" errors where C is a drive letter.)

The "jinja": true setting also enables debugging for Flask's default Jinja templating engine.

If you want to run Flask's development server in development mode, use the following configuration:

```json
{
    "name": "Python Debugger: Flask (development mode)",
    "type": "debugpy",
    "request": "launch",
    "module": "flask",
    "env": {
        "FLASK_APP": "app.py",
        "FLASK_ENV": "development"
    },
    "args": [
        "run"
    ],
    "jinja": true
},
```

<a name="debugger-not-working"></a>

## Troubleshooting

There are many reasons why the debugger may not work. Sometimes the debug console reveals specific causes, but the main reasons are as follows:
- Make sure the [Python Debugger extension](https://marketplace.visualstudio.com/items?itemName=ms-python.debugpy) is installed and enabled in VS Code by opening the Extensions view (kb(workbench.view.extensions)) and searching for @installed python debugger.

- The path to the python executable is incorrect: check the path of your selected interpreter by running the Python: Select Interpreter command and looking at the current value:

Troubleshooting wrong Python interpreter when debugging

- You have "type" set to the deprecated value "python" in your launch.json file: replace "python" with "debugpy" instead to work with the Python Debugger extension.

- There are invalid expressions in the watch window: clear all expressions from the Watch window and restart the debugger.
- If you're working with a multi-threaded app that uses native thread APIs (such as the Win32 CreateThread function rather than the Python threading APIs), it's presently necessary to include the following source code at the top of whichever file you want to debug:

    ```python
    import debugpy
    debugpy.debug_this_thread()
    ```

- If you are working with a Linux system, you may receive a "timed out" error message when trying to apply a debugger to any running process. To prevent this, you can temporarily run the following command:

    ```bash
    echo 0 | sudo tee /proc/sys/kernel/yama/ptrace_scope
    ```
