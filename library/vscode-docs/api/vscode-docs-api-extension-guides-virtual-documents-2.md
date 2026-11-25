---
title: "Virtual Documents: Add Editor Commands"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/virtual-documents.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Virtual Documents: Add Editor Commands."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-virtual-documents.md
---

# Virtual Documents

> Source: https://code.visualstudio.com/api/extension-guides/virtual-documents.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Virtual Documents: Add Editor Commands.

## Add Editor Commands

Editor actions can be added which only interact with documents provided by an associated content provider. This is a sample command that reverses what the cow just said:

```ts
// register a command that updates the current cowsay
subscriptions.push(
  vscode.commands.registerCommand('cowsay.backwards', async () => {
    if (!vscode.window.activeTextEditor) {
      return; // no editor
    }
    let { document } = vscode.window.activeTextEditor;
    if (document.uri.scheme !== myScheme) {
      return; // not my scheme
    }
    // get path-components, reverse it, and create a new uri
    let say = document.uri.path;
    let newSay = say
      .split('')
      .reverse()
      .join('');
    let newUri = document.uri.with({ path: newSay });
    await vscode.window.showTextDocument(newUri, { preview: false });
  })
);
```

The snippet above checks that we have an active editor and that its document is one of our scheme. These checks are needed because commands are available (and executable) to everyone. Then the path-component of the uri is reversed and a new uri is created from it, last an editor is opened.

To top things with an editor command a declarative part in package.json is needed. In the contributes-section add this config:

```json
"menus": {
  "editor/title": [
    {
      "command": "cowsay.backwards",
      "group": "navigation",
      "when": "resourceScheme == cowsay"
    }
  ]
}
```

This references the cowsay.backwards-command that is defined in the contributes/commands-section and says it should appear in the editor title menu (the toolbar in the upper right corner). Now, just that would mean the command always shows, for every editor. That's what the when-clause is used for - it describes what condition must be true to show the action. In this sample it states that the scheme of the document in the editor must be the cowsay-scheme. The configuration is then repeated for the commandPalette-menu - it shows all commands by default.

cowsay-bwd

## Events and Visibility

Document providers are first-class citizens in VS Code. Their contents appear in regular text documents, and they use the same infrastructure as files. However, that also means that "your" documents cannot hide. They appear in onDidOpenTextDocument and onDidCloseTextDocument-events and are part of vscode.workspace.textDocuments. The rule for everyone is to check the scheme of documents and then decide if you want to do something with the document.

## File System API

If you need more flexibility and power take a look at the [FileSystemProvider](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) API. It allows you to implement a full file system, having files, folders, binary data, file-deletion, creation and more.

You can find a sample extension with source code at: [https://github.com/microsoft/vscode-extension-samples/tree/main/fsprovider-sample/README.md](https://github.com/microsoft/vscode-extension-samples/tree/main/fsprovider-sample/README.md).

When VS Code is opened on a folder or workspace of a such a file system we call it a virtual workspace. When a virtual workspace is open in a VS Code window, this is shown by a label in the remote indicator in the lower left corner, similar to remote windows. See the [Virtual Workspace Guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-virtual-workspaces.md) how extensions can support that setup.
