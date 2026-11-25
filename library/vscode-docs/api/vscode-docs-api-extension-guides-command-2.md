---
title: "Commands: Command URIs (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/command.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Commands: Command URIs (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-command.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-command-3.md
---

# Commands

> Source: https://code.visualstudio.com/api/extension-guides/command.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Commands: Command URIs (cont. 1).

## Command URIs (cont. 1)

```ts
import * as vscode from 'vscode';

export function activate(context: vscode.ExtensionContext) {
  vscode.languages.registerHoverProvider(
    'javascript',
    new class implements vscode.HoverProvider {
      provideHover(
        document: vscode.TextDocument,
        _position: vscode.Position,
        _token: vscode.CancellationToken
      ): vscode.ProviderResult<vscode.Hover> {
        const args = [{ resourceUri: document.uri }];
        const stageCommandUri = vscode.Uri.parse(
          `command:git.stage?${encodeURIComponent(JSON.stringify(args))}`
        );
        const contents = new vscode.MarkdownString(`[Stage file](${stageCommandUri})`);
        contents.isTrusted = true;
        return new vscode.Hover(contents);
      }
    }()
  );
}
```

You can enable command URIs in [webviews](by-subject/vscode-docs/api/vscode-docs-api-extension-guides-webview.md) by setting enableCommandUris in the WebviewOptions when the webview is created.

## Registering a command

[vscode.commands.registerCommand](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) binds a command ID to a handler function in your extension:

```ts
import * as vscode from 'vscode';

export function activate(context: vscode.ExtensionContext) {
  const command = 'myExtension.sayHello';

  const commandHandler = (name: string = 'world') => {
    console.log(`Hello ${name}!!!`);
  };

  context.subscriptions.push(vscode.commands.registerCommand(command, commandHandler));
}
```

The handler function will be invoked whenever the myExtension.sayHello command is executed, be it programmatically with executeCommand, from the VS Code UI, or through a keybinding.

## Command handler arguments

The arguments passed to a handler registered with registerCommand depend on how you invoke the command:

| Invocation | Arguments passed to the handler |
| --- | --- |
| vscode.commands.executeCommand(commandId, ...args) | The arguments after the command ID, in the same order. |
| Command URI | The elements of the JSON array in the URI query, as described in Command URIs. |
| Command Palette | No arguments for a command contributed by your extension. An active editor or Explorer selection does not add arguments. |
| Keyboard shortcut | The keybinding's args value as a single argument, if specified. An array in args is passed as one array, not as separate arguments. See [Command arguments](by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md). |
| Menu item | Context supplied by the menu, such as a document URI or selected resources. See [Menu command arguments](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md). |

A when clause controls whether a menu item is visible. It does not pass its context keys to the command handler.

If you expose a command in both a resource menu and the Command Palette, handle calls without a resource argument. Use the URI passed by the menu when one is available: the target of a context menu can differ from the active editor. For example, this command logs the menu's resource URI, or falls back to the active text editor when no URI is supplied:

```ts
import * as vscode from 'vscode';

export function activate(context: vscode.ExtensionContext) {
  context.subscriptions.push(
    vscode.commands.registerCommand('myExtension.logResource', (resource?: unknown) => {
      const uri = resource instanceof vscode.Uri
        ? resource
        : vscode.window.activeTextEditor?.document.uri;

      if (!uri) {
        return;
      }

      console.log(uri.toString());
    })
  );
}
```

## Command handler arguments (cont. 1)

[vscode.commands.registerTextEditorCommand](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) has a different callback signature: it supplies the active TextEditor and a TextEditorEdit before the command arguments. It only runs when a text editor is active.
