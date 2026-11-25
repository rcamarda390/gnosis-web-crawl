---
title: "Node.js debugging in VS Code: Launch configuration attributes"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/nodejs/nodejs-debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Node.js debugging in VS Code: Launch configuration attributes."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging-4.md
---

# Node.js debugging in VS Code

> Source: https://code.visualstudio.com/docs/nodejs/nodejs-debugging.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Node.js debugging in VS Code: Launch configuration attributes.

## Launch configuration attributes

Debugging configurations are stored in a launch.json file located in your workspace's .vscode folder. An introduction into the creation and use of debugging configuration files is in the general [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging-configuration.md) article.

Below is a reference of common launch.json attributes specific to the Node.js debugger. You can view the complete set of options in the [vscode-js-debug options](https://github.com/microsoft/vscode-js-debug/blob/main/OPTIONS.md) documentation.

The following attributes are supported in launch configurations of type launch and attach:

* outFiles - array of [glob patterns](https://code.visualstudio.com/docs/editor/glob-patterns.md) for locating generated JavaScript files. See section [Source maps](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md).
* resolveSourceMapLocations - an array of [glob patterns](https://code.visualstudio.com/docs/editor/glob-patterns.md) for locations where source maps should be parsed. See section [Source maps](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md).
* timeout - when restarting a session, give up after this number of milliseconds. See section [Attaching to Node.js](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md).
* stopOnEntry - break immediately when the program launches.
* localRoot - VS Code's root directory. See section [Remote debugging](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md) below.
* remoteRoot - Node's root directory. See section [Remote debugging](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md) below.
* smartStep- try to automatically step over code that doesn't map to source files. See section [Smart stepping](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md).
* skipFiles - automatically skip files covered by these [glob patterns](https://code.visualstudio.com/docs/editor/glob-patterns.md). See section [Skipping uninteresting code](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md).
* trace - enable diagnostic output.

These attributes are only available for launch configurations of request type launch:

## Launch configuration attributes (cont. 1)

* program - an absolute path to the Node.js program to debug.
* args - arguments passed to the program to debug. This attribute is of type array and expects individual arguments as array elements.
* cwd - launch the program to debug in this directory.
* runtimeExecutable - absolute path to the runtime executable to be used. Default is node. See section [Launch configuration support for 'npm' and other tools](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md).
* runtimeArgs - optional arguments passed to the runtime executable.
* runtimeVersion - if "[nvm](https://github.com/creationix/nvm)" (or "[nvm-windows](https://github.com/coreybutler/nvm-windows)") or "[nvs](https://github.com/jasongin/nvs)" is used for managing Node.js versions, this attribute can be used to select a specific version of Node.js. See section [Multi version support](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md) below.
* env - optional environment variables. This attribute expects environment variables as a list of string typed key/value pairs.
* envFile - optional path to a file containing environment variable definitions. See section [Load environment variables from external file](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md) below.
* console - the console to launch the program (internalConsole, integratedTerminal, externalTerminal). See section [Node Console](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md) below.
* outputCapture - if set to std, output from the process stdout/stderr will be shown in the Debug Console, instead of listening to output over the debug port. This is useful for programs or log libraries that write directly to the stdout/stderr streams instead of using console.* APIs.

This attribute is only available for launch configurations of request type attach:
