---
title: "Integrate with External Tools via Tasks: Defining a problem matcher (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/tasks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Integrate with External Tools via Tasks: Defining a problem matcher (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks-9.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks-11.md
---

# Integrate with External Tools via Tasks

> Source: https://code.visualstudio.com/docs/debugtest/tasks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Integrate with External Tools via Tasks: Defining a problem matcher (cont. 1).

## Defining a problem matcher (cont. 1)

```json
{
    // The problem is owned by the cpp language service.
    "owner": "cpp",
    // The file name for reported problems is relative to the opened folder.
    "fileLocation": ["relative", "${workspaceFolder}"],
    // The name that will be shown as the source of the problem.
    "source": "gcc",
    // The actual pattern to match problems in the output.
    "pattern": {
        // The regular expression. Example to match: helloWorld.c:5:3: warning: implicit declaration of function ‘printf’ [-Wimplicit-function-declaration]
        "regexp": "^(.*):(\\d+):(\\d+):\\s+(warning|error):\\s+(.*)$",
        // The first match group matches the file name which is relative.
        "file": 1,
        // The second match group matches the line on which the problem occurred.
        "line": 2,
        // The third match group matches the column at which the problem occurred.
        "column": 3,
        // The fourth match group matches the problem's severity. Can be ignored. Then all problems are captured as errors.
        "severity": 4,
        // The fifth match group matches the message.
        "message": 5
    }
}
```

Note that the file, line, and message properties are mandatory. The fileLocation specifies whether the file paths that are produced by the task output and matched in the problem are absolute or relative. If the task produces both absolute and relative paths, you can use the autoDetect file location. With autoDetect, paths are first tested as absolute paths, and if the file doesn't exist then the path is assumed to be relative.

The severity specifies which problem severity to use if the pattern doesn't include one. The possible values for severity are error, warning, or info.

Here is a finished tasks.json file with the code above (comments removed) wrapped with the actual task details:

## Defining a problem matcher (cont. 2)

```json
{
    "version": "2.0.0",
    "tasks": [
        {
            "label": "build",
            "command": "gcc",
            "args": ["-Wall", "helloWorld.c", "-o", "helloWorld"],
            "problemMatcher": {
                "owner": "cpp",
                "fileLocation": ["relative", "${workspaceFolder}"],
                "source": "gcc",
                "pattern": {
                    "regexp": "^(.*):(\\d+):(\\d+):\\s+(warning|error):\\s+(.*)$",
                    "file": 1,
                    "line": 2,
                    "column": 3,
                    "severity": 4,
                    "message": 5
                }
            }
        }
    ]
}
```

Running it inside VS Code and pressing kb(workbench.actions.view.problems) to get the list of problems gives you the following output:

GCC Problem Matcher

>Note: The [C/C++ extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode.cpptools) includes problem matchers for GCC so there is no need to define our own.

There are a couple more properties that can be used inside a pattern. These are:

* location - If the problem location is line or line,column or startLine,startColumn,endLine,endColumn, then our generic location match group can be used.
* endLine - The match group index for the problem's end line. Can be omitted if no end line value is provided by the compiler.
* endColumn - The match group index for the problem's end column. Can be omitted if no end column value is provided by the compiler.
* code - The match group index for the problem's code. Can be omitted if no code value is provided by the compiler.

You can also define a problem matcher that captures only a file. To do so, define a pattern with the optional kind attribute set to file. In this case, there is no need to provide a line or location property.
