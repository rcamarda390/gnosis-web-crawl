---
title: "Variables reference: Why aren't variables in tasks.json being resolved?"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/reference/variables-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Variables reference: Why aren't variables in tasks.json being resolved?."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-reference-variables-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-reference-variables-reference-4.md
---

# Variables reference

> Source: https://code.visualstudio.com/docs/reference/variables-reference.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Variables reference: Why aren't variables in tasks.json being resolved?.

## Why aren't variables in tasks.json being resolved?

Not all values in tasks.json support variable substitution. Specifically, only command, args, and options support variable substitution. Input variables in the inputs section will not be resolved as nesting of input variables is not supported.

## How can I know a variable's actual value?

One easy way to check a variable's runtime value is to create a VS Code [task](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md) to output the variable value to the console. For example, to see the resolved value for ${workspaceFolder}, you can create and run (Terminal > Run Task) the following simple 'echo' task in tasks.json:

```json
{
    "version": "2.0.0",
    "tasks": [
        {
            "label": "echo",
            "type": "shell",
            "command": "echo ${workspaceFolder}"
        }
    ]
}
```

## Related resources

- [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md)
- [Tasks](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md)
