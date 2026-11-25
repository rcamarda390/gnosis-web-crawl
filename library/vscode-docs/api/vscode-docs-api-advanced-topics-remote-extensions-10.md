---
title: "Supporting Remote Development and GitHub Codespaces: Communicating between extensions using commands"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/advanced-topics/remote-extensions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Supporting Remote Development and GitHub Codespaces: Communicating between extensions using commands."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions.md
  - by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions-9.md
  - by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions-11.md
---

# Supporting Remote Development and GitHub Codespaces

> Source: https://code.visualstudio.com/api/advanced-topics/remote-extensions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Supporting Remote Development and GitHub Codespaces: Communicating between extensions using commands.

## Communicating between extensions using commands

Some extensions return APIs as a part of their activation that are intended for use by other extensions (via vscode.extension.getExtension(extensionName).exports). While these will work if all extensions involved are on the same side (either all UI Extensions or all Workspace Extensions), these will not work between UI and Workspace Extensions.

Fortunately, VS Code automatically routes any executed commands to the correct extension regardless of its location. You can freely invoke any command (including those provided by other extensions) without worrying about impacts.

If you have a set of extensions that need to interact with one another, exposing functionality using a private command can help you avoid unexpected impacts. However, any objects you pass in as parameters will be "stringified" (JSON.stringify) before being transmitted, so the object cannot have cyclic references and will end up as a "plain old JavaScript object" on the other side.

For example:

```typescript
import * as vscode from 'vscode';

export async function activate(context: vscode.ExtensionContext) {
    // Register the private echo command
    const echoCommand = vscode.commands.registerCommand('_private.command.called.echo',
        (value: string) => {
            return value;
        }
    );
    context.subscriptions.push(echoCommand);
}
```

See the [command API guide](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-command.md) for details on working with commands.

## Using the Webview API

Like the clipboard API, the [Webview API](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-webview.md) is always run on the user's local machine or in the browser, even when used from a Workspace Extension. This means that many webview-based extensions should just work, even when used in remote workspaces or Codespaces. However, there are some considerations to be aware of so that your webview extension works properly when run remotely.

## Always use asWebviewUri

You should use the asWebviewUri API to manage extension resources. Using this API instead of hard coding vscode-resource:// URIs is required to ensure the Codespaces browser-based editor works with your extension. See the [Webview API](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-webview.md) guide for details, but here is a quick example.

You can use the API in your content as follows:

```typescript
// Create the webview
const panel = vscode.window.createWebviewPanel(
    'catWebview',
    'Cat Webview',
    vscode.ViewColumn.One);

// Get the content Uri
const catGifUri = panel.webview.asWebviewUri(
    vscode.Uri.joinPath(context.extensionUri, 'media', 'cat.gif'));

// Reference it in your content
panel.webview.html = `<!DOCTYPE html>
<html>
<body>
    <img src="${catGifUri}" width="300" />
</body>
</html>`;
```
