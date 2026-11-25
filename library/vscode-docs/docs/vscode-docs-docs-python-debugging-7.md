---
title: "Python debugging in VS Code: args"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python debugging in VS Code: args."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging-8.md
---

# Python debugging in VS Code

> Source: https://code.visualstudio.com/docs/python/debugging.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python debugging in VS Code: args.

## args

Specifies arguments to pass to the Python program. Each element of the argument string that's separated by a space should be contained within quotes, for example:

```json
"args": ["--quiet", "--norepeat", "--port", "1593"],
```

If you want to provide different arguments per debug run, you can set args to "${command:pickArgs}". This will prompt you to enter arguments each time you start a debug session.

> Note: There is a difference in how "${command:pickArgs}" and ["${command:pickArgs}"] are parsed, with specific notice to the usage of []. As an array, all arguments are passed as a single string, without brackets each argument is passed as its own string.

## stopOnEntry

When set to true, breaks the debugger at the first line of the program being debugged. If omitted (the default) or set to false, the debugger runs the program to the first breakpoint.

## console

Specifies how program output is displayed as long as the defaults for redirectOutput aren't modified.

| Value                            | Where output is displayed                                          |
|----------------------------------|--------------------------------------------------------------------|
| "internalConsole"              | VS Code debug console. If redirectOutput is set to False, no output is displayed.                                 |
| "integratedTerminal" (default) | [VS Code Integrated Terminal](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md). If redirectOutput is set to True, output is also displayed in the debug console.|
| "externalTerminal"             | Separate console window. If redirectOutput is set to True, output is also displayed in the debug console. |

## purpose

 There is more than one way to configure the Run button, using the purpose option. Setting the option to debug-test, defines that the configuration should be used when debugging tests in VS Code.
However, setting the option to debug-in-terminal, defines that the configuration should only be used when accessing the Run Python File button on the top-right of the editor (regardless of whether the Run Python File or Debug Python File options the button provides is used).
Note: The purpose option can't be used to start the debugger through kbstyle(F5) or Run > Start Debugging.

## autoReload

Allows for the automatic reload of the debugger when changes are made to code after the debugger execution has hit a breakpoint. To enable this feature set {"enable": true} as shown in the following code.

```json
{
   "name": "Python Debugger: Current File",
   "type": "debugpy",
   "request": "launch",
   "program": "${file}",
   "console": "integratedTerminal",
   "autoReload": {
      "enable": true
 }
}
```

> Note: When the debugger performs a reload, code that runs on import might be executed again. To avoid this situation, try to only use imports, constants, and definitions in your module, placing all code into functions. Alternatively, you can also use if __name__=="__main__" checks.

## subProcess

Specifies whether to enable subprocess debugging. Defaults to false, set to true to enable. For more information, see [multi-target debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md).

## cwd

Specifies the current working directory for the debugger, which is the base folder for any relative paths used in code. If omitted, defaults to ${workspaceFolder} (the folder open in VS Code).

As an example, say ${workspaceFolder} contains a py_code folder containing app.py, and a data folder containing salaries.csv. If you start the debugger on py_code/app.py, then the relative paths to the data file vary depending on the value of cwd:

| cwd | Relative path to data file |
| --- | --- |
| Omitted or ${workspaceFolder} | data/salaries.csv |
| ${workspaceFolder}/py_code | ../data/salaries.csv |
| ${workspaceFolder}/data | salaries.csv |
