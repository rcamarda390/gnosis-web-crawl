---
title: "Custom Editor API: CustomDocument"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/custom-editors.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Custom Editor API: CustomDocument."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-custom-editors.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-custom-editors-4.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-custom-editors-6.md
---

# Custom Editor API

> Source: https://code.visualstudio.com/api/extension-guides/custom-editors.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Custom Editor API: CustomDocument.

## CustomDocument

With custom editors, your extension is responsible for implementing its own document model with the CustomDocument interface. This leaves your extension free to store whatever data it needs on a CustomDocument in order to interact with your custom editor, but it also means that your extension must implement basic document operations such as saving and backing up file data for hot exit.

There is one CustomDocument per opened file. Users can open multiple editors for a single resource—such as by splitting the current custom editor—but all those editors will be backed by the same CustomDocument.

## Custom Editor lifecycle

supportsMultipleEditorsPerDocument

By default, VS Code only allows there to be one editor for each custom document. This limitation makes it easier to correctly implement a custom editor as you do not have to worry about synchronizing multiple custom editor instances with each other.

If your extension can support it however, we recommend setting supportsMultipleEditorsPerDocument: true when registering your custom editor so that multiple editor instances can be opened for the same document. This will make your custom editors behave more like VS Code's normal text editors.

Opening Custom Editors
When the user opens a file that matches the customEditor contribution point, VS Code fires an onCustomEditor [activation event](by-subject/vscode-docs/api/vscode-docs-api-references-activation-events.md) and then invokes the provider registered for the provided view type. A CustomEditorProvider has two roles: providing the document for the custom editor and then providing the editor itself. Here's an ordered list of what happens for the catCustoms.pawDraw editor from the [custom editor extension sample][sample]:

1. VS Code fires an onCustomEditor:catCustoms.pawDraw activation event.

    This activates our extension if it has not already been activated. We must also make sure our extension registers a CustomReadonlyEditorProvider or CustomEditorProvider for catCustoms.pawDraw during activation.

1. VS Code calls openCustomDocument on our CustomReadonlyEditorProvider or CustomEditorProvider registered for catCustoms.pawDraw editors.

    Here our extension is given a resource uri and must return a new CustomDocument for that resource. This is the point at which our extension should create its document internal model for that resource. This may involve reading and parsing the initial resource state from disk or initializing our new CustomDocument.
