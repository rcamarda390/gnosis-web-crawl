---
title: "Task Provider"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/task-provider.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Task Provider."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-task-provider-2.md
---

# Task Provider

> Source: https://code.visualstudio.com/api/extension-guides/task-provider.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Task Provider.

Users normally define [tasks](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md) in Visual Studio Code in a tasks.json file. However, there are some tasks during software development that can be automatically detected by a VS Code extension with a Task Provider. When the Tasks: Run Task command is run from VS Code, all active Task Providers contribute tasks that the user can run. While the tasks.json file lets the user manually define a task for a specific folder or workspace, a Task Provider can detect details about a workspace and then automatically create a corresponding VS Code Task. For example, a Task Provider could check if there is a specific build file, such as make or Rakefile, and create a build task. This topic describes how extensions can auto-detect and provide tasks to end-users.

This guide teaches you how to build a Task Provider that auto-detects tasks defined in [Rakefiles](https://ruby.github.io/rake/). The complete source code is at: [https://github.com/microsoft/vscode-extension-samples/tree/main/task-provider-sample](https://github.com/microsoft/vscode-extension-samples/tree/main/task-provider-sample).

## Task Definition

To uniquely identify a task in the system, an extension contributing a task needs to define the properties that identify a task. In the Rake example, the task definition looks like this:

```json
"taskDefinitions": [
    {
        "type": "rake",
        "required": [
            "task"
        ],
        "properties": {
            "task": {
                "type": "string",
                "description": "The Rake task to customize"
            },
            "file": {
                "type": "string",
                "description": "The Rake file that provides the task. Can be omitted."
            }
        }
    }
]
```

This contributes a task definition for rake tasks. The task definition has two attributes task and file. task is the name of the Rake task and file points to the Rakefile that contains the task. The task property is required, the file property is optional. If the file attribute is omitted, the Rakefile in the root of the workspace folder is used.

### When clause

A task definition may optionally have a when property. The when property specifies the condition under which a task of this type will be available. The when property functions in the same way [as other places in VS Code](by-subject/vscode-docs/api/vscode-docs-api-references-when-clause-contexts.md), where there is a when property. The following contexts should always be considered when creating a task definition:

- shellExecutionSupported: True when VS Code can run ShellExecution tasks, such as when VS Code is run as a desktop application or when using one of the remote extensions, such as Dev Containers.
- processExecutionSupported: True when VS Code can run ProcessExecution tasks, such as when VS Code is run as a desktop application or when using one of the remote extensions, such as Dev Containers. Currently, it will always have the same value as shellExecutionSupported.
- customExecutionSupported: True when VS Code can run CustomExecution. This is always true.
