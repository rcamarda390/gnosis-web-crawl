---
title: "Supporting Remote Development and GitHub Codespaces: Persisting extension data or state"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/advanced-topics/remote-extensions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Supporting Remote Development and GitHub Codespaces: Persisting extension data or state."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions.md
  - by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions-5.md
  - by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions-7.md
---

# Supporting Remote Development and GitHub Codespaces

> Source: https://code.visualstudio.com/api/advanced-topics/remote-extensions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Supporting Remote Development and GitHub Codespaces: Persisting extension data or state.

## Persisting extension data or state

In some cases, your extension may need to persist state information that does not belong in settings.json or a separate workspace configuration file (for example .eslintrc). To solve this problem, VS Code provides a set of helpful storage properties on the vscode.ExtensionContext object passed to your extension during activation. If your extension already takes advantage of these properties, it should continue to function regardless of where it runs.

However, if your extension relies on current VS Code pathing conventions (for example ~/.vscode) or the presence of certain OS folders (for example ~/.config/Code on Linux) to persist data, you may run into problems. Fortunately, it should be simple to update your extension and avoid these challenges.

If you are persisting simple key-value pairs, you can store workspace specific or global state information using vscode.ExtensionContext.workspaceState or vscode.ExtensionContext.globalState respectively. If your data is more complicated than key-value pairs, the  globalStorageUri and storageUri properties provide "safe" URIs that you can use to read/write global workspace-specific information in a file.

To use the APIs:

## Persisting extension data or state (cont. 1)

```TypeScript
import * as vscode from 'vscode';

export function activate(context: vscode.ExtensionContext) {
    context.subscriptions.push(
        vscode.commands.registerCommand('myAmazingExtension.persistWorkspaceData', async () => {
            if (!context.storageUri) {
                return;
            }

            // Create the extension's workspace storage folder if it doesn't already exist
            try {
                // When folder doesn't exist, and error gets thrown
                await vscode.workspace.fs.stat(context.storageUri);
            } catch {
                // Create the extension's workspace storage folder
                await vscode.workspace.fs.createDirectory(context.storageUri)
            }

            const workspaceData = vscode.Uri.joinPath(context.storageUri, 'workspace-data.json');
            const writeData = new TextEncoder().encode(JSON.stringify({ now: Date.now() }));
            vscode.workspace.fs.writeFile(workspaceData, writeData);
        }
    ));

    context.subscriptions.push(
        vscode.commands.registerCommand('myAmazingExtension.persistGlobalData', async () => {

        if (!context.globalStorageUri) {
            return;
        }

        // Create the extension's global (cross-workspace) folder if it doesn't already exist
        try {
            // When folder doesn't exist, and error gets thrown
            await vscode.workspace.fs.stat(context.globalStorageUri);
        } catch {
            await vscode.workspace.fs.createDirectory(context.globalStorageUri)
        }

        const workspaceData = vscode.Uri.joinPath(context.globalStorageUri, 'global-data.json');
        const writeData = new TextEncoder().encode(JSON.stringify({ now: Date.now() }));
        vscode.workspace.fs.writeFile(workspaceData, writeData);
    ));
}
```

## Sync user global state between machines

If your extension needs to preserve some user state across different machines then provide the state to [Settings Sync](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings-sync.md) using vscode.ExtensionContext.globalState.setKeysForSync. This can help prevent displaying the same welcome or updates page to users on multiple machines.

There is an example of using setKeysforSync in the [Extension Capabilities](by-subject/vscode-docs/api/vscode-docs-api-extension-capabilities-common-capabilities.md) topic.
