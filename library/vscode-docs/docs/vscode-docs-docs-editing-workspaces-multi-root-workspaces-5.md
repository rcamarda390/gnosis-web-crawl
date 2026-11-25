---
title: "Multi-root Workspaces: Extensions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/workspaces/multi-root-workspaces.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Multi-root Workspaces: Extensions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-multi-root-workspaces.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-multi-root-workspaces-4.md
---

# Multi-root Workspaces

> Source: https://code.visualstudio.com/docs/editing/workspaces/multi-root-workspaces.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Multi-root Workspaces: Extensions.

## Extensions

If you are an extension author, you can review our [Adopting Multi Root Workspace APIs](https://github.com/microsoft/vscode/wiki/Adopting-Multi-Root-Workspace-APIs) guide to learn about VS Code multi-root workspace APIs and how to make your extension work well across multiple folders.

Below are some of the popular extensions that have adopted the multi-root workspace APIs.

<div class="marketplace-extensions-multi-root-ready"></div>

Note: If an extension doesn't yet support multiple folders, it will still work in the first folder of your multi-root workspace.

### Extension recommendations

VS Code supports folder level extension recommendations through the extensions.json files under the folder's .vscode subfolder. You can also provide global Workspace extension recommendations by adding them to your .code-workspace file. You can use the Extensions: Configure Recommended Extensions (Workspace Folder) command to open your Workspace file and add extension identifiers ({publisherName}.{extensionName}) to the extensions.recommendations array.

```json
{
    "folders": [
        {
            "path": "vscode"
        },
        {
            "path": "vscode-docs"
        }
    ],
    "extensions": {
        "recommendations": [
            "eg2.tslint",
            "dbaeumer.vscode-eslint",
            "esbenp.prettier-vscode"
        ]
    }
}
```

## Next steps

* [What is a VS Code "workspace"?](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspaces.md) - More about single-folder and multi-root workspaces.
* [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) - Learn how to set up debugging for your application.
* [Tasks](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md) - Tasks let you run external tools like compilers within VS Code.

## Common questions

### How can I go back to working with a single project folder?

You can either close the Workspace and open the folder directly or remove the folder from Workspace.

### As an extension author what do I need to do?

See our [Adopting Multi Root Workspace APIs](https://github.com/microsoft/vscode/wiki/Adopting-Multi-Root-Workspace-APIs) guide. Most extensions can easily support multi-root workspaces.
