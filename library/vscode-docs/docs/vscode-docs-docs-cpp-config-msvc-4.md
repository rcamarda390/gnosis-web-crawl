---
title: "Configure VS Code for Microsoft C++: Debug helloworld.cpp"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/cpp/config-msvc.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Configure VS Code for Microsoft C++: Debug helloworld.cpp."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-msvc.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-msvc-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-msvc-5.md
---

# Configure VS Code for Microsoft C++

> Source: https://code.visualstudio.com/docs/cpp/config-msvc.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configure VS Code for Microsoft C++: Debug helloworld.cpp.

## Debug helloworld.cpp

To debug your code,

1. Go back to helloworld.cpp so that it is the active file.
1. Set a breakpoint by clicking on the editor margin or using F9 on the current line.
screenshot of breakpoint in helloworld.cpp
1. From the drop-down next to the play button, select Debug C/C++ File.
Screenshot of play button drop-down
1. Choose C/C++: cl.exe build and debug active file from the list of detected compilers on your system (you'll only be asked to choose a compiler the first time you run or debug helloworld.cpp).
C++ debug configuration dropdown

The play button has two modes: Run C/C++ File and Debug C/C++ File. It will default to the last-used mode. If you see the debug icon in the play button, you can select the play button to debug, instead of selecting the drop-down menu item.

If you get an error trying to build and debug with cl.exe, make sure you have started VS Code from the Developer Command Prompt for Visual Studio using the code . shortcut.

Error notification when trying to use MSVC without running VS Code from the Developer Command Prompt for VS

## Explore the debugger

Before you start stepping through the code, let's take a moment to notice several changes in the user interface:

- The Integrated Terminal appears at the bottom of the source code editor. In the Debug Output tab, you see output that indicates the debugger is up and running.
- The editor highlights the line where you set a breakpoint before starting the debugger:

Initial breakpoint

- The Run and Debug view on the left shows debugging information. You'll see an example later in the tutorial.

- At the top of the code editor, a debugging control panel appears. You can move this around the screen by grabbing the dots on the left side.

Debugging controls

## Step through the code

Now you're ready to start stepping through the code.

1. Click or press the Step over icon in the debugging control panel.

Step over button

   This will advance program execution to the first line of the for loop, and skip over all the internal function calls within the vector and string classes that are invoked when the msg variable is created and initialized. Notice the change in the Variables window on the left.

Debugging windows

   In this case, the errors are expected because, although the variable names for the loop are now visible to the debugger, the statement has not executed yet, so there is nothing to read at this point. The contents of msg are visible, however, because that statement has completed.

1. Press Step over again to advance to the next statement in this program (skipping over all the internal code that is executed to initialize the loop). Now, the Variables window shows information about the loop variables.
1. Press Step over again to execute the cout statement. (Note that the C++ extension does not print any output to the Debug Console until the loop exits.)
1. If you like, you can keep pressing Step over until all the words in the vector have been printed to the console. But if you are curious, try pressing the Step Into button to step through source code in the C++ standard library!

Breakpoint in gcc standard library header

   To return to your own code, one way is to keep pressing Step over. Another way is to set a breakpoint in your code by switching to the helloworld.cpp tab in the code editor, putting the insertion point somewhere on the cout statement inside the loop, and pressing kb(editor.debug.action.toggleBreakpoint). A red dot appears in the gutter on the left to indicate that a breakpoint has been set on this line.

Breakpoint in main

## Step through the code (cont. 1)

   Then press kb(workbench.action.debug.start) to start execution from the current line in the standard library header. Execution will break on cout. If you like, you can press kb(editor.debug.action.toggleBreakpoint) again to toggle off the breakpoint.
