---
title: "Node.js debugging in VS Code: Attaching to Node.js"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/nodejs/nodejs-debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Node.js debugging in VS Code: Attaching to Node.js."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging-7.md
---

# Node.js debugging in VS Code

> Source: https://code.visualstudio.com/docs/nodejs/nodejs-debugging.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Node.js debugging in VS Code: Attaching to Node.js.

## Attaching to Node.js

If you want to attach the VS Code debugger to an external Node.js program, launch Node.js as follows:

```bash
node --inspect program.js
```

or if the program shouldn't start running, but must wait for the debugger to attach:

```bash
node --inspect-brk program.js
```

Options to attach the debugger to your program:

* Open a "process picker" that lists all potential candidate processes and let you pick one, or
* Create an "attach" configuration that explicitly specifies all configuration options and then press F5.

Let's go through these options in detail:

## Attach to Node Process action

The Attach to Node Process command from the Command Palette (kb(workbench.action.showCommands)) opens a Quick Pick menu that lists all potential processes that are available to the Node.js debugger:

Node.js Process picker

The individual processes listed in the picker show the debug port and process ID. Once you select your Node.js process in that list, the Node.js debugger will try to attach to it.

In addition to Node.js processes, the picker also shows other programs that were launched with one of the various forms --inspect arguments. This makes it possible to attach to Electron's or VS Code's helper processes.

## Setting up an "Attach" configuration

This option requires more work but in contrast to the previous two options it allows you to configure various debug configuration options explicitly.

The simplest "attach" configuration looks like this:

```json
{
    "name": "Attach to Process",
    "type": "node",
    "request": "attach",
    "port": 9229
}
```

The port 9229 is the default debug port of the --inspect and --inspect-brk options. To use a different port (for example 12345), add it to the options like this: --inspect=12345 and --inspect-brk=12345 and change the port attribute in the launch configuration to match.

To attach to a Node.js process that hasn't been started in debug mode, you can do this by specifying the process ID of the Node.js process as a string:

```json
{
    "name": "Attach to Process",
    "type": "node",
    "request": "attach",
    "processId": "53426"
}
```

To avoid repeatedly entering a new process ID in the launch configuration, Node debug supports a command variable PickProcess that will open the process picker (from above).

Using the PickProcess variable the launch configuration looks like this:

```json
{
    "name": "Attach to Process",
    "type": "node",
    "request": "attach",
    "processId": "${command:PickProcess}"
}
```

## Stop debugging

Using the Debug: Stop action (available in the Debug toolbar or via the Command Palette) stops the debug session.

If the debug session was started in "attach" mode (and the red terminate button in the Debug toolbar shows a superimposed "plug"), pressing Stop disconnects the Node.js debugger from the debuggee that then continues execution.

If the debug session is in "launch" mode, pressing Stop does the following:

1. When pressing Stop for the first time, the debuggee is requested to shut down gracefully by sending a SIGINT signal. The debuggee is free to intercept this signal and clean up anything as necessary and then shut down. If there are no breakpoints (or problems) in that shutdown code, the debuggee and the debug session will terminate.

2. However, if the debugger hits a breakpoint in the shutdown code or if the debuggee does not terminate properly by itself, then the debug session will not end. In this case, pressing Stop again will force terminate the debuggee and its child processes (SIGKILL).

If you see that a debug session doesn't end when you press the red Stop button, then press the button again to force a shutdown of the debuggee.

On Windows, pressing Stop forcibly kills the debuggee and its child processes.
