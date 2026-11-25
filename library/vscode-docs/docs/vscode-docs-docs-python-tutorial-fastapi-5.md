---
title: "FastAPI Tutorial in Visual Studio Code: Create routes (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/tutorial-fastapi.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use FastAPI Tutorial in Visual Studio Code: Create routes (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-fastapi.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-fastapi-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-tutorial-fastapi-6.md
---

# FastAPI Tutorial in Visual Studio Code

> Source: https://code.visualstudio.com/docs/python/tutorial-fastapi.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use FastAPI Tutorial in Visual Studio Code: Create routes (cont. 2).

## Create routes (cont. 2)

4. Add a breakpoint next to the if quantity <= 0 statement, by clicking on the left margin of the line number (or kb(editor.debug.action.toggleBreakpoint)). The debugger will stop prior to the execution of that line, so you can inspect the code line by line.

Breakpoint set next to the first line in the add_item function

5. Start the debugger (kb(workbench.action.debug.start)), and then navigate to http://127.0.0.1:8000/docs in the browser.

    There should be a Swagger interface with the two endpoints available in the app: /items and root (/).

Swagger UI displaying two endpoints: /items and /

6. Select the down arrow next to the /items route to expand it, and then the Try it out button that appears on the right side.

"Try it out" button displayed next to the /items route in the Swagger UI

7. Add a grocery list item by passing a string to the item_name field and a number to quantity. For example, you could provide apple as the item_name and 2 as the quantity.

8. Select Execute.

Execute button displayed below the /items route

9. Open VS Code again and notice the debugger has stopped at the breakpoint you set earlier.

Debugger stopped at the breakpoint set in the add_item function

    On the left side, all local and global variables defined at this point are displayed in the Variables window, under the Run and Debug view. In our example, item_name is set to 'apple' and quantity is set to 2 under the locals variable view, as well as an empty grocery_list dictionary under the globals variable view.

Variables window displayed in the Run and Debug view, with the item and grocery_list variables highlighted

    Now let's use VS Code's Debug Console to do some exploration.

10. Select the quantity <= 0 statement, right-click on the editor and select Evaluate in Debug Console:

Evaluate in Debug Console option displayed in the context menu when right-clicking on a line of code

## Create routes (cont. 3)

    This opens the Debug Console and runs the selected expression. As expected in our example, the expression evaluates to False.

    The Debug Console can be a powerful tool to quickly test expressions and better understand the state of your code at the time of a breakpoint. You can also use it to run arbitrary code, such as calling functions or printing variables. You can learn more about Python debugging in VS Code in the [Python tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial.md).

    You can now continue the execution of the code by selecting Continue in the Debug view tool bar, or by pressing kb(workbench.action.debug.continue).

    Finally, let's add the remaining routes for the application so we can list all items or specific items, as well as remove them from our grocery list. You can leave the debugger running as it will automatically reload the application when you save the changes you make in the next step.

11. Replace the content in main.py with the code below:
