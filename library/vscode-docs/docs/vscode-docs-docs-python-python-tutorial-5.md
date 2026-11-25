---
title: "Getting Started with Python in VS Code: Install and use packages"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/python-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Getting Started with Python in VS Code: Install and use packages."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial-6.md
---

# Getting Started with Python in VS Code

> Source: https://code.visualstudio.com/docs/python/python-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Getting Started with Python in VS Code: Install and use packages.

## Install and use packages

Let's build upon the previous example by using packages.

In Python, packages are how you obtain any number of useful code libraries, typically from [PyPI](https://pypi.org/), that provide additional functionality to your program. For this example, you use the numpy package to generate a random number.

Return to the Explorer view (the top-most icon on the left side, which shows files), open hello.py, and paste in the following source code:

```python
import numpy as np

msg = "Roll a dice!"
print(msg)

print(np.random.randint(1,9))
```

> Tip: If you enter the above code by hand, you may find that auto-completions change the names after the as keywords when you press kbstyle(Enter) at the end of a line. To avoid this, type a space, then kbstyle(Enter).

Next, run the file in the debugger using the "Python: Current file" configuration as described in the last section.

You should see the message, "ModuleNotFoundError: No module named 'numpy'". This message indicates that the required package isn't available in your interpreter. If you're using an Anaconda distribution or have previously installed the numpy package you may not see this message.

To install the numpy package, stop the debugger and use one of the following methods:

Option 1: Use the Package Management UI

1. Open the Python sidebar and expand Environment Managers
2. Right-click on your environment and select Manage Packages
3. Search for numpy and select Install

Option 2: Use the terminal

Run Terminal: Create New Terminal (kb(workbench.action.terminal.new)) from the Command Palette. This command opens a command prompt for your selected interpreter.

To install the required packages in your virtual environment, enter the following commands as appropriate for your operating system:

## Install and use packages (cont. 1)

   ```bash
   # Don't use with Anaconda distributions because they include matplotlib already.

   # macOS
   python3 -m pip install numpy

   # Windows (may require elevation)
   python -m pip install numpy

   # Linux (Debian)
   apt-get install python3-tk
   python3 -m pip install numpy
   ```

Now, rerun the program, with or without the debugger, to view the output!

## Managing dependencies across environments

When working on Python projects, it's essential to manage your dependencies effectively. One useful tip is to use the pip freeze > requirements.txt command. This command helps you create a requirements.txt file that lists all the packages installed in your virtual environment. This file can then be used to recreate the same environment elsewhere.

> [!TIP]
> When you create a new environment using Python: Create Environment or the + button in the Environment Managers view, the extension automatically detects and installs dependencies from requirements.txt or pyproject.toml if present in your workspace.

Follow these steps to create a requirements.txt file:
1. Activate your virtual environment, if you haven’t already.

   ```bash
   source venv/bin/activate  # On macOS/Linux
   ```

   ```powershell
   .\venv\Scripts\activate   # On Windows
   ```

2. Generate the requirements.txt file.

   ```powershell
   pip freeze > requirements.txt
   ```

You can now use the newly generated requirements.txt file to install dependencies in another environment. Furthermore, you can continue to add dependencies to it as your project may grow in complexity.

   ```powershell
   pip install -r requirements.txt
   ```

By following these steps, you ensure that your project dependencies are consistent across different environments, making it easier to collaborate with others and deploy your project.

Congrats on completing the Python tutorial! During the course of this tutorial, you learned how to create a Python project, create a virtual environment, run and debug your Python code, and install Python packages. Explore additional resources to learn how to get the most out of Python in Visual Studio Code!
