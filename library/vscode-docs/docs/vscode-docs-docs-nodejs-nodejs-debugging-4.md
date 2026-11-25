---
title: "Node.js debugging in VS Code: Launch configuration attributes (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/nodejs/nodejs-debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Node.js debugging in VS Code: Launch configuration attributes (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging-5.md
---

# Node.js debugging in VS Code

> Source: https://code.visualstudio.com/docs/nodejs/nodejs-debugging.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Node.js debugging in VS Code: Launch configuration attributes (cont. 2).

## Launch configuration attributes (cont. 2)

* restart - restart the connection on termination. See section [Restarting debug session automatically](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md).
* port - debug port to use. See sections [Attaching to Node.js](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md) and [Remote debugging](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md).
* address - TCP/IP address of the debug port. See sections [Attaching to Node.js](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md) and [Remote debugging](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md).
* processId - the debugger tries to attach to this process after having sent a USR1 signal. With this setting, the debugger can attach to an already running process that was not started in debug mode. When using the processId attribute, the debug port is determined automatically based on the Node.js version (and the used protocol) and cannot be configured explicitly. So don't specify a port attribute.
* continueOnAttach - whether to continue the process if it's paused when we attach to it. This option is useful if you launch your program with --inspect-brk.

## Launch configurations for common scenarios

You can trigger IntelliSense (kb(editor.action.triggerSuggest)) in your launch.json file to see launch configuration snippets for commonly used Node.js debugging scenarios.

Launch configuration snippets for Node.js

You can also bring up the snippets with the Add Configuration... button in the lower right of the launch.json editor window.

Add Configuration button

The following snippets are available:

## Launch configurations for common scenarios (cont. 1)

* Launch Program: Launch a Node.js program in debug mode.
* Launch via npm: Launch a Node.js program through an npm 'debug' script. You can use an npm debug script from your launch configuration if it has been defined in your package.json. The debug port used in the npm script must correspond to the port specified in the snippet.
* Attach: Attach to the debug port of a locally running Node.js program. Make sure that the Node.js program to debug has been started in debug mode, and the debug port used is the same as the one specified in the snippet.
* Attach to Remote Program: Attach to the debug port of a Node.js program running on the host specified by the address attribute. Make sure that the Node.js program to debug has been started in debug mode, and the debug port used is the same as the one specified in the snippet. To help VS Code map source files between your workspace and the filesystem of the remote host, make sure to specify correct paths for the localRootand remoteRoot attributes.
* Attach by Process ID: Open the process picker to select a node or gulp process for debugging. With this launch configuration, you can even attach to a node or gulp process that was not started in debug mode.
* Nodemon Setup: Use nodemon to relaunch a debug session automatically whenever the JavaScript source has changed. Make sure that you have nodemon installed globally. Note that terminating the debug session only terminates the program to debug, not nodemon itself. To terminate nodemon, press kbstyle(Ctrl+C) in the Integrated Terminal.
* Mocha Tests: Debug mocha tests in a test folder of your project. Make sure that your project has 'mocha' installed in its node_modules folder.
* Yeoman generator: Debug a yeoman generator. The snippet asks you to specify the name of the generator. Make sure that your project has 'yo' installed in its node_modules folder and that your generated project has been installed for debugging by running npm link in the project folder.

## Launch configurations for common scenarios (cont. 2)

* Gulp task: Debug a gulp task. Make sure that your project has 'gulp' installed in its node_modules folder.
* Electron Main: Debug the main Node.js process of an Electron application. The snippet assumes that the Electron executable has been installed inside the node_modules/.bin directory of the workspace.
