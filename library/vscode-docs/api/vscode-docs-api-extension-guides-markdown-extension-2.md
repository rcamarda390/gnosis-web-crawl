---
title: "Markdown Extension: Add code block editors (Experimental)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/markdown-extension.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Markdown Extension: Add code block editors (Experimental)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-markdown-extension.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-markdown-extension-3.md
---

# Markdown Extension

> Source: https://code.visualstudio.com/api/extension-guides/markdown-extension.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Markdown Extension: Add code block editors (Experimental).

## Add code block editors (Experimental)

Extensions can replace fenced code blocks with interactive, iframe-based editors in the Markdown editor. For example, an extension can provide a form editor for JSON, a diagram editor, or a task progress view. The code block remains the canonical document content and stays synchronized with the contributed editor.

> [!NOTE]
> Markdown code block editors are experimental and apply to the Markdown editor, not the standard Markdown preview. The contribution point and extension export API might change.

Code block editors only load in a [trusted workspace](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md). In Restricted Mode, the Markdown editor does not load contributed code block editors or their resources.

## Register a static code block editor

Use the markdown.codeBlockEditorProviders contribution point to select fenced code blocks and provide an HTML entry point:

```json
{
  "contributes": {
    "markdown.codeBlockEditorProviders": [
      {
        "id": "taskProgress",
        "selector": {
          "language": "task-progress"
        },
        "source": {
          "kind": "static",
          "entrypoint": "./editor/index.html"
        },
        "runtimeKey": "task-progress-v1",
        "contentType": "text",
        "initialHeight": 80
      }
    ]
  }
}
```

This contribution replaces fenced code blocks whose info string is exactly task-progress:

````markdown
```task-progress
- [x] Create the extension
- [ ] Publish the extension
```
````

The provider supports these properties:

| Property | Required | Description |
| --- | --- | --- |
| id | Yes | Identifies the provider within the extension. The value must not be empty. |
| selector | Yes | Selects an exact info string with language, or all info strings that start with a value by using languagePrefix. Specify one selector type. Values must not be empty. |
| source | Yes | Uses an extension-relative HTML entrypoint for a static provider, or an extension export API for an exportApi provider. |
| runtimeKey | No | Identifies compatible iframe runtimes that can be reused. The value must contain 1 to 256 characters. |
| contentType | No | Represents code block content as text or json. The default is text. |
| initialHeight | No | Reserves a positive height in pixels until the editor reports its measured height. |
| sandbox | No | Sets the maximum optional iframe permissions the provider can request. Supported properties are forms, downloads, pointerLock, and clipboardWrite. Each permission defaults to false. |

The entrypoint path is relative to the extension root. Relative scripts, stylesheets, and other assets in the HTML resolve from the entry point's directory.
