---
title: "Custom Editor API: CustomEditor vs CustomTextEditor"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/custom-editors.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Custom Editor API: CustomEditor vs CustomTextEditor."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-custom-editors.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-custom-editors-3.md
---

# Custom Editor API

> Source: https://code.visualstudio.com/api/extension-guides/custom-editors.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Custom Editor API: CustomEditor vs CustomTextEditor.

## CustomEditor vs CustomTextEditor

There are two classes of custom editors: custom text editors and custom editors. The main difference between these is how they define their document model.

A CustomTextEditorProvider uses VS Code's standard [TextDocument](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) as its data model. You can use a CustomTextEditor for any text based file types. CustomTextEditors are considerably easier to implement because VS Code already knows how to work with text files and can therefore implement operations such as save and backing up files for hot exit.

With a CustomEditorProvider on the other hand, your extension brings its own document model. This means that you can use a CustomEditor for binary formats such as images, but it also means that your extension is responsible for a lot more, including implementing save and backing. You can skip over much of this complexity if your custom editor is readonly, such as custom editors for previews.

When trying to decide which type of custom editor to use, the decision is usually simple: if you are working with a text based file format use CustomTextEditorProvider, for binary file formats use CustomEditorProvider.

## Contribution point

The customEditors [contribution point](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) is how your extension tells VS Code about the custom editors that it provides. For example, VS Code needs to know what types of files your custom editor works with as well as how to identify your custom editor in any UI.

Here's a basic customEditor contribution for the [custom editor extension sample][sample]:

```json
"contributes": {
  "customEditors": [
    {
      "viewType": "catEdit.catScratch",
      "displayName": "Cat Scratch",
      "selector": [
        {
          "filenamePattern": "*.cscratch"
        }
      ],
      "priority": "default"
    }
  ]
}
```

customEditors is an array, so your extension can contribute multiple custom editors. Let's break down the custom editor entry itself:

- viewType - Unique identifier for your custom editor.

    This is how VS Code ties a custom editor contribution in the package.json to your custom editor implementation in code. This must be unique across all extensions, so instead of a generic viewType such as "preview" make sure to use one that is unique to your extension, for example "viewType": "myAmazingExtension.svgPreview"

- displayName - Name that identifies the custom editor in VS Code's UI.

    The display name is shown to the user in VS Code UI such as the View: Reopen with dropdown.

- selector - Specifies which files a custom editor is active for.

    The selector is an array of one or more [glob patterns](https://code.visualstudio.com/docs/editor/glob-patterns). These glob patterns are matched against file names to determine if the custom editor can be used for them. A filenamePattern such as *.png will enable the custom editor for all PNG files.

    You can also create more specific patterns that match on file or directory names, for example **/translations/*.json.

- priority - (optional) Specifies when the custom editor is used.

    priority controls when a custom editor is used when a resource is open. Possible values are:

## Contribution point (cont. 1)

    - "default" - Try to use the custom editor for every file that matches the custom editor's selector. If there are multiple custom editors for a given file, the user will have to select which custom editor they want to use.
    - "option" - Do not use the custom editor by default but allow users to switch to it or configure it as their default.

## Custom editor activation

When a user opens one of your custom editors, VS Code fires an onCustomEditor:VIEW_TYPE activation event. During activation, your extension must call registerCustomEditorProvider to register a custom editor with the expected viewType.

It's important to note that onCustomEditor is only called when VS Code needs to create an instance of your custom editor. If VS Code is merely showing the user some information about an available custom editor—such as with the View: Reopen with command—your extension will not be activated.
