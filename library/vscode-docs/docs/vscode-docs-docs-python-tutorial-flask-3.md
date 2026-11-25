---
title: "Flask Tutorial in Visual Studio Code: Create and run a minimal Flask app"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/tutorial-flask.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Flask Tutorial in Visual Studio Code: Create and run a minimal Flask app."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-flask.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-flask-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-flask-4.md
---

# Flask Tutorial in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/tutorial-flask.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Flask Tutorial in Visual Studio Code: Create and run a minimal Flask app.

## Create and run a minimal Flask app

1. In VS Code, create a new file in your project folder named app.py using either File > New from the menu, pressing kbstyle(Ctrl+N), or using the new file icon in the Explorer View (shown below).

Flask tutorial: new file icon in Explorer View

1. In app.py, add code to import Flask and create an instance of the Flask object. If you type the code below (instead of using copy-paste), you can observe VS Code's [IntelliSense and auto-completions](by-subject/vscode-docs/docs/vscode-docs-docs-python-editing.md):

    ```python
    from flask import Flask
    app = Flask(__name__)
    ```

1. Also in app.py, add a function that returns content, in this case a simple string, and use Flask's app.route decorator to map the URL route / to that function:

    ```python
    @app.route("/")
    def home():
        return "Hello, Flask!"
    ```

    > Tip: You can use multiple decorators on the same function, one per line, depending on how many different routes you want to map to the same function.

1. Save the app.py file (kb(workbench.action.files.save)).

1. In the Integrated Terminal, run the app by entering python -m flask run, which runs the Flask development server. The development server looks for app.py by default. When you run Flask, you should see output similar to the following:

    ```bash
    (.venv) D:\py\\hello_flask>python -m flask run
     * Environment: production
       WARNING: Do not use the development server in a production environment.
       Use a production WSGI server instead.
     * Debug mode: off
     * Running on http://127.0.0.1:5000/ (Press CTRL+C to quit)
    ```

    If you see an error that the Flask module cannot be found, make sure you've run python -m pip install flask in your virtual environment as described at the end of the previous section.

    Also, if you want to run the development server on a different IP address or port, use the host and port command-line arguments, as with --host=0.0.0.0 --port=80.

## Create and run a minimal Flask app (cont. 1)

1. To open your default browser to the rendered page, kbstyle(Ctrl+click) the http://127.0.0.1:5000/ URL in the terminal.

Flask tutorial: the running app in a browser

1. Observe that when you visit a URL like /, a message appears in the debug terminal showing the HTTP request:

    ```bash
    127.0.0.1 - - [11/Jul/2018 08:40:15] "GET / HTTP/1.1" 200 -
    ```

1. Stop the app by using kbstyle(Ctrl+C) in the terminal.

> Tip: When using a different filename than app.py, such as webapp.py, you will need to define an environment variable named FLASK_APP and set its value to your chosen file. Flask's development server then uses the value of FLASK_APP instead of the default file app.py. For more information, see [Flask command line interface](https://flask.palletsprojects.com/en/1.1.x/cli/).
