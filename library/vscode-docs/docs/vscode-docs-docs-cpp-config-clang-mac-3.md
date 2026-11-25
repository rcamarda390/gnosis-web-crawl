---
title: "Using Clang in Visual Studio Code: Debug helloworld.cpp"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/cpp/config-clang-mac.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Using Clang in Visual Studio Code: Debug helloworld.cpp."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-clang-mac.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-clang-mac-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-clang-mac-4.md
---

# Using Clang in Visual Studio Code

> Source: https://code.visualstudio.com/docs/cpp/config-clang-mac.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Using Clang in Visual Studio Code: Debug helloworld.cpp.

## Debug helloworld.cpp

To debug your code,

1. Go back to helloworld.cpp so that it is the active file.

1. Set a breakpoint by clicking on the editor margin or using F9 on the current line.

screenshot of breakpoint in helloworld.cpp

1. From the drop-down next to the play button, select Debug C/C++ File.

Screenshot of play button drop-down

1. Choose C/C++: clang++ build and debug active file from the list of detected compilers on your system (you'll only be asked to choose a compiler the first time you run or debug helloworld.cpp).

Build and debug task

1. You will see the task execute and print out the output to the Terminal window.

Hello World Terminal Output

The play button has two modes: Run C/C++ File and Debug C/C++ File. The default is the last-used mode. If you see the debug icon in the play button, you can select the play button to debug, instead of selecting the drop-down menu item.

## Explore the debugger

Before you start stepping through the code, let's take a moment to notice several changes in the user interface:

- The Integrated Terminal appears at the bottom of the source code editor. In the Debug Console tab, you see output that indicates the debugger is up and running.
- The editor highlights the line where you set a breakpoint before starting the debugger:

Initial breakpoint

- The Run and Debug view in the Activity Bar shows debugging information.

- At the top of the code editor, a debugging control panel appears. You can move this around the screen by grabbing the dots on the left side.

Debugging controls

## Step through the code

Now you're ready to start stepping through the code.

1. Select the Step over icon in the debugging control panel so that the for (const string& word : msg) statement is highlighted.

Step over button

    The Step Over command skips over all the internal function calls within the vector and string classes that are invoked when the msg variable is created and initialized. Notice the change in the Variables window. The contents of msg are visible because that statement has completed.
1. Press Step over again to advance to the next statement (skipping over all the internal code that is executed to initialize the loop). Now, the Variables window shows information about the loop variable.
1. Press Step over again to execute the cout statement.
1. If you like, you can keep pressing Step over until all the words in the vector have been printed to the console. But if you are curious, try pressing the Step Into button to step through source code in the C++ standard library!

## Set a watch

You might want to keep track of the value of a variable as your program executes. You can do this by setting a watch on the variable.

1. In the Watch window, select the plus sign and type word in the text box. This is the name of the loop variable. Now view the Watch window as you step through the loop.

Watch window

    Note: the value of the watch variable is only available when the program execution is within the scope of the variable. For example, for a loop variable, the value is only available when the program is executing the loop.

1. Add another watch by adding this statement before the loop: int i = 0;. Then, inside the loop, add this statement: ++i;. Now add a watch for i as you did in the previous step.

1. You can hover over any variable with the mouse pointer while execution is paused to quickly view its value.

Mouse hover
