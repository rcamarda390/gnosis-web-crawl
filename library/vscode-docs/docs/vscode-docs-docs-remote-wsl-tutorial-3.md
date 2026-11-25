---
title: "Remote development in WSL: Debugging"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/wsl-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Remote development in WSL: Debugging."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl-tutorial.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl-tutorial-2.md
---

# Remote development in WSL

> Source: https://code.visualstudio.com/docs/remote/wsl-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Remote development in WSL: Debugging.

## Debugging

With your tools set up, let's take this one step further. Set a breakpoint on line 1 of hello.py by clicking in the gutter to the left of the line number or by putting the cursor on the line and pressing kb(editor.debug.action.toggleBreakpoint).

set breakpoint

Now, press kb(workbench.action.debug.start) to run your application. You will be asked how to run the application, and since this is a simple file, just choose Python File.

select debug configuration

The app will start, and you'll hit the breakpoint. You can inspect variables, create watches, and navigate the call stack.

Press kb(workbench.action.debug.stepOver) to step and you'll see the output of the print statement in the debug console.

VS Code debug view

You get the full development experience of Visual Studio Code, using the Linux instance installed in WSL.

If you want to open another folder in WSL, open the File menu and choose Open Folder. You'll get a minimal file and folder navigator for the Linux file system, not the Windows file system.

open folder navigator

If you want to switch back to the Windows, select the Show Local option and you'll get the standard Windows File Open dialog.

## Ending your WSL connection

You can end your session in WSL and go back to running VS Code locally with File > Close Remote Connection.

## Congratulations

Congratulations, you've successfully completed this tutorial!

Next, check out the other Remote Development extensions.

* [Remote - SSH](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-ssh)
* [Dev Containers](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers)

Or get them all by installing the
[Remote Development](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.vscode-remote-extensionpack) Extension Pack.
