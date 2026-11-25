---
title: "Debug code with Visual Studio Code: Troubleshoot debugging"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Debug code with Visual Studio Code: Troubleshoot debugging."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging-3.md
---

# Debug code with Visual Studio Code

> Source: https://code.visualstudio.com/docs/debugtest/debugging.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Debug code with Visual Studio Code: Troubleshoot debugging.

## Troubleshoot debugging

### The debugger doesn't start

Confirm that the required runtime or SDK and debugger extension are installed. For a compiled language, check that the application builds. Read the error notification and debugger output for the failing command or missing dependency.

If you use launch.json, check the selected configuration and follow [Troubleshoot launch configurations](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging-configuration.md).

### Execution doesn't pause at a breakpoint

* Use Run > Start Debugging, not Run Without Debugging. If you start your application from a terminal, follow your debugger's instructions for attaching to it.
* Confirm that the breakpoint is enabled and is on an executable line in the code being run. Hover over a hollow breakpoint to read why it couldn't be registered.
* Trigger the code path that contains the breakpoint. For example, a server might need a request before that code runs.
* If the wrong file runs, check the active editor or the selected configuration's entry point. For transpiled or compiled code, consult your debugger's guidance on source maps or debug symbols.

### Variables or expressions aren't available

Pause execution and select the relevant frame in CALL STACK. Confirm that you entered expressions in the Debug Console, not shell commands in the terminal. If the program has finished, start debugging again.

## Multi-target debugging

For applications with multiple processes, such as a client and a server, start one debug session and then start another. When more than one session is active:

* Each session appears as a top-level item in the CALL STACK section.
* The Debug toolbar shows the active session and provides a dropdown for switching sessions.
* Debug actions apply to the active session.

For a repeatable setup that starts multiple debug configurations together, create a [compound launch configuration](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging-configuration.md).

## Remote debugging

Remote debugging support depends on the debugger extension. Review the extension's documentation for connection requirements and supported environments.

The built-in Node.js debugger supports remote debugging. For setup details, see [Remote debugging with Node.js](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md).

## Debugger extensions

VS Code includes debugging support for Node.js and for JavaScript, TypeScript, and languages that compile to JavaScript.

For other languages and runtimes, install an extension from the [Visual Studio Marketplace](https://marketplace.visualstudio.com/vscode/Debuggers). You can also select Install Additional Debuggers from the Run menu.

Debugger extensions define their supported launch configurations, breakpoint types, expression syntax, and remote debugging capabilities. Consult the extension documentation when an option described in this article is unavailable.

## Next steps

* [Configure debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging-configuration.md) - Create and customize reusable launch.json configurations.
* [Debug Node.js applications](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md) - Learn about the built-in JavaScript and Node.js debugger.
* [Fix coding errors with Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-editing-copilot-smart-actions.md) - Use AI-assisted tools to investigate and fix problems.
* [Fix a bug with an agent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-fix-a-bug-with-agents.md): use your reproduction and debugger findings to add a regression test and verify a focused fix.
