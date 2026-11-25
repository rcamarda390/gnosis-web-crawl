---
title: "Getting Started with Python in VS Code: Configure and run the debugger"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/python-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Getting Started with Python in VS Code: Configure and run the debugger."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial-5.md
---

# Getting Started with Python in VS Code

> Source: https://code.visualstudio.com/docs/python/python-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Getting Started with Python in VS Code: Configure and run the debugger.

## Configure and run the debugger

Let's now try debugging our Python program. Debugging support is provided by the [Python Debugger extension](https://marketplace.visualstudio.com/items?itemName=ms-python.debugpy), which is automatically installed with the Python extension. To ensure it has been installed correctly, open the Extensions view (kb(workbench.view.extensions)) and search for @installed python debugger. You should see the Python Debugger extension listed in the results.

Python Debugger extension shown in installed extensions view in VS Code.

Next, set a breakpoint on line 2 of hello.py by placing the cursor on the print call and pressing kb(editor.debug.action.toggleBreakpoint). Alternately, click in the editor's left gutter, next to the line numbers. When you set a breakpoint, a red circle appears in the gutter.

Setting a breakpoint in hello.py

Next, to initialize the debugger, press kb(workbench.action.debug.start). Since this is your first time debugging this file, a configuration menu will open from the Command Palette allowing you to select the type of debug configuration you would like for the opened file.

List of Python debugger configuration options

> Note: VS Code uses JSON files for all of its various configurations; launch.json is the standard name for a file containing debugging configurations.

Select Python File, which is the configuration that runs the current file shown in the editor using the currently selected Python interpreter.

The debugger will start, and then stop at the first line of the file breakpoint. The current line is indicated with a yellow arrow in the left margin. If you examine the Local variables window at this point, you can see that the msg variable appears in the Local pane.

Debugging step 2 - variable defined

## Configure and run the debugger (cont. 1)

A debug toolbar appears along the top with the following commands from left to right: continue (kb(workbench.action.debug.continue)), step over (kb(workbench.action.debug.stepOver)), step into (kb(workbench.action.debug.stepInto)), step out (kb(workbench.action.debug.stepOut)), restart (kb(workbench.action.debug.restart)), and stop (kb(workbench.action.debug.stop)).

Debugging toolbar

The Status Bar also changes color (orange in many themes) to indicate that you're in debug mode. Keep the program paused at the breakpoint while you inspect its variables.

Hover over msg in the editor to see its current value, Roll a dice!.

To evaluate expressions while paused, open View > Debug Console (kb(workbench.debug.action.toggleRepl)). Enter the following lines, one by one, at the > prompt at the bottom of the console:

```python
msg
msg.capitalize()
msg.split()
```

Debugging step 3 - using the debug console

After inspecting the values, select Continue on the Debug toolbar (kb(workbench.action.debug.continue)) to run the program to completion. With the Python File configuration, Roll a dice! appears in the integrated terminal. VS Code exits debugging mode once the program is complete.

To inspect the variables again, start debugging with kb(workbench.action.debug.start). The program pauses at the same breakpoint.

To stop running a program before it's complete, use the red square stop button on the debug toolbar (kb(workbench.action.debug.stop)), or use the Run > Stop debugging menu command.

For full details, see [Debugging configurations](by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging.md), which includes notes on how to use a specific Python interpreter for debugging.

## Configure and run the debugger (cont. 2)

> Tip: Use Logpoints instead of print statements: Developers often litter source code with print statements to quickly inspect variables without necessarily stepping through each line of code in a debugger. In VS Code, you can instead use Logpoints. A Logpoint is like a breakpoint except that it logs a message to the console and doesn't stop the program. For more information, see [Logpoints](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) in the main VS Code debugging article.
