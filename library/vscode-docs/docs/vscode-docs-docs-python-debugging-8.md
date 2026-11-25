---
title: "Python debugging in VS Code: redirectOutput"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python debugging in VS Code: redirectOutput."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging-7.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging-9.md
---

# Python debugging in VS Code

> Source: https://code.visualstudio.com/docs/python/debugging.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python debugging in VS Code: redirectOutput.

## redirectOutput

When set to true (the default for internalConsole), causes the debugger to print all output from the program into the VS Code debug output window. If set to false (the default for integratedTerminal and externalTerminal), program output is not displayed in the debugger output window.

This option is typically disabled when using "console": "integratedTerminal" or "console": "externalTerminal" because there's no need to duplicate the output in the debug console.

## justMyCode

When omitted or set to true (the default), restricts debugging to user-written code only. Set to false to also enable debugging of standard library functions.

## django

When set to true, activates debugging features specific to the Django web framework.

## sudo

When set to true and used with "console": "externalTerminal", allows for debugging apps that require elevation. Using an external console is necessary to capture the password.

## pyramid

When set to true, ensures that a Pyramid app is launched with [the necessary pserve command](https://docs.pylonsproject.org/projects/pyramid/en/latest/narr/startup.html?highlight=pserve).

## env

Sets optional environment variables for the debugger process beyond system environment variables, which the debugger always inherits. The values for these variables must be entered as strings.

## envFile

Optional path to a file that contains environment variable definitions. See [.env file support](by-subject/vscode-docs/docs/vscode-docs-docs-python-environments.md).

## gevent

If set to true, enables debugging of [gevent monkey-patched code](https://www.gevent.org/intro.html).

## jinja

When set to true, activates debugging features specific to the [Jinja](https://jinja.palletsprojects.com) templating framework.

## Breakpoints and logpoints

The Python Debugger extension supports [breakpoints](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) and [logpoints](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) for debugging code. For a short walkthrough of basic debugging and using breakpoints, see [Tutorial - Configure and run the debugger](by-subject/vscode-docs/docs/vscode-docs-docs-python-python-tutorial.md).

### Conditional breakpoints

Breakpoints can also be set to trigger based on expressions, hit counts, or a combination of both. The Python Debugger extension supports hit counts that are integers, in addition to integers preceded by the ==, >, >=, <, <=, and % operators. For example, you could set a breakpoint to trigger after five occurrences by setting a hit count of >5  For more information, see [conditional breakpoints](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) in the main VS Code debugging article.

### Invoking a breakpoint in code

In your Python code, you can call debugpy.breakpoint() at any point where you want to pause the debugger during a debugging session.

### Breakpoint validation

The Python Debugger extension automatically detects breakpoints that are set on non-executable lines, such as pass statements or the middle of a multiline statement. In such cases, running the debugger moves the breakpoint to the nearest valid line to ensure that code execution stops at that point.
