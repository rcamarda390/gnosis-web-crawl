---
title: "Contribution Points: Sorting of groups (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/references/contribution-points.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Contribution Points: Sorting of groups (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-17.md
  - by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points-19.md
---

# Contribution Points

> Source: https://code.visualstudio.com/api/references/contribution-points.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Contribution Points: Sorting of groups (cont. 1).

## Sorting of groups (cont. 1)

- 1_create - Commands related to creating terminals.
- 3_run - Commands related to running/executing something in the terminal.
- 5_manage - Commands related to managing a terminal.
- 7_configure - Commands related to terminal configuration.

The terminal context menu has these default groups:

- 1_create - Commands related to creating terminals.
- 3_edit - Commands related to manipulating text, the selection or the clipboard.
- 5_clear - Commands related to clearing the terminal.
- 7_kill - Commands related to closing/killing the terminal.
- 9_config - Commands related to terminal configuration.

The Timeline view item context menu has these default groups:

- inline - Important or frequently used timeline item commands. Rendered as a toolbar.
- 1_actions - Commands related to working with timeline items.
- 5_copy - Commands related to copying timeline item information.

The Extensions view context menu has these default groups:

- 1_copy - Commands related to copying extension information.
- 2_configure - Commands related to configuring an extension.

## Sorting inside groups

The order inside a group depends on the title or an order-attribute. The group-local order of a menu item is specified by appending @<number> to the group identifier as shown below:

```json
{
  "editor/title": [
    {
      "when": "editorHasSelection",
      "command": "extension.Command",
      "group": "myGroup@1"
    }
  ]
}
```

## contributes.notebookRenderer

Contribute an output renderer for notebooks. Notebook renderers are responsible for taking cell output data with specific MIME types and displaying rich visual representations in notebook cells (ranging from plain text and images to interactive web components).

Here is a basic notebookRenderer contribution:

```json
{
  "contributes": {
    "notebookRenderer": [
      {
        "id": "my-notebook-renderer",
        "displayName": "My Custom Output Renderer",
        "entrypoint": "./out/renderer.js",
        "mimeTypes": [
          "application/vnd.my-custom-format+json",
          "text/x-custom-data"
        ]
      }
    ]
  }
}
```

notebookRenderer is an array, so your extension can contribute multiple output renderers.

- id - Unique identifier for the notebook renderer.
- displayName - Human-readable name of the renderer, displayed in VS Code's UI (such as output format pickers).
- entrypoint - Path to the script loaded in the webview to render output. Can be:
  - A string path relative to the extension root (for example, "./out/renderer.js").
  - An object specifying path and extends to augment an existing renderer (for example, {"extends": "vscode.markdown-it-renderer", "path": "./out/customMarkdown.js"}).
- mimeTypes - Array of MIME types that the renderer handles. Output with matching MIME types will be routed to this renderer.
- requiresMessaging - (optional) Defines if communication with the extension host via createRendererMessaging is required. Possible values are "always", "optional", and "never" (default).

You can learn more in the [Notebooks](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-notebook.md) extension guide.
