---
title: "Tutorial: Generate AI-powered code annotations by using the Language Model API: Add a button to the editor title bar"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/ai/language-model-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Tutorial: Generate AI-powered code annotations by using the Language Model API: Add a button to the editor title bar."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-language-model-tutorial.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-language-model-tutorial-4.md
---

# Tutorial: Generate AI-powered code annotations by using the Language Model API

> Source: https://code.visualstudio.com/api/extension-guides/ai/language-model-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tutorial: Generate AI-powered code annotations by using the Language Model API: Add a button to the editor title bar.

## Add a button to the editor title bar

You can enable your command to be invoked from places other than the Command Palette. In our case, we can add a button to the top of the current tab that allows the user to easily toggle the annotations.

To do this, modify the "contributes" portion of the package.json as follows:

```json
"contributes": {
  "commands": [
    {
      "command": "code-tutor.annotate",
      "title": "Toggle Tutor Annotations",
      "icon": "$(comment)"
    }
  ],
  "menus": {
    "editor/title": [
      {
        "command": "code-tutor.annotate",
        "group": "navigation"
      }
    ]
  }
}
```

This causes a button to appear in the navigation area (right-side) of the editor title bar. The "icon" comes from the [Product Icon Reference](by-subject/vscode-docs/api/vscode-docs-api-references-icons-in-labels.md).

Restart your extension with the green arrow or press kbstyle(F5) if the extension is not already running. You should now see a comment icon that will trigger the "Toggle Tutor Annotations" command.

A comment icon appears in the title bar of the active tab in VS Code

## Next Steps

In this tutorial, you learned how to create a VS Code extension that integrates AI into the editor with the language model API. You used the VS Code extension API to get the code from the current tab, sent it to the model with a custom prompt, and then parsed and displayed the model result right in the editor using decorators.

To add a conversational teaching workflow, [package a code-tutor plugin with skills, MCP tools, and MCP Apps](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md). Keep editor-specific functionality, such as annotations and diagnostics, in the extension and expose it through [extension tools](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-tools.md) when the agent needs it.

You can find the complete source code for this tutorial in the [vscode-extensions-sample repository](https://github.com/microsoft/vscode-extension-samples/tree/main/lm-api-tutorial).

## Related content

- [Language Model API extension guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-language-model.md)
* [Agent plugins](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md)
* [MCP tools and Apps](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-ai-mcp.md)
