---
title: "Programmatic Language Features: Incrementally Format Code as the User Types"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/language-extensions/programmatic-language-features.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Programmatic Language Features: Incrementally Format Code as the User Types."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-programmatic-language-features.md
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-programmatic-language-features-10.md
---

# Programmatic Language Features

> Source: https://code.visualstudio.com/api/language-extensions/programmatic-language-features.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Programmatic Language Features: Incrementally Format Code as the User Types.

## Incrementally Format Code as the User Types

Provide the user with support for formatting text as they type.

Note: The user [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) editor.formatOnType controls whether source code gets formatted or not as the user types.

Visual indicators for formatting as code is typed

#### Language Server Protocol

In the response to the initialize method, your language server needs to announce that it provides formatting as the user types. It also needs to tell the client on which characters formatting should be triggered. moreTriggerCharacters is optional.

```json
{
    ...
    "capabilities" : {
        "documentOnTypeFormattingProvider" : {
            "firstTriggerCharacter": "}",
            "moreTriggerCharacter": [";", ","]
        }
        ...
    }
}
```

In addition, your language server needs to respond to the textDocument/onTypeFormatting request.

#### Direct Implementation

```typescript
class GoOnTypingFormatter implements vscode.OnTypeFormattingEditProvider{
    public provideOnTypeFormattingEdits(
        document: vscode.TextDocument, position: vscode.Position,
        ch: string, options: vscode.FormattingOptions, token: vscode.CancellationToken):
        vscode.ProviderResult<vscode.TextEdit[]> {
    ...
    }
}

export function activate(ctx: vscode.ExtensionContext): void {
    ...
    ctx.subscriptions.push(
        vscode.languages.registerOnTypeFormattingEditProvider(
            GO_MODE, new GoOnTypingFormatter()));
    ...
}
```

> Basic
>
> Don't provide formatting support.

> Advanced
>
> You should always return the smallest possible text edits that result in the source code being formatted. This is crucial to ensure that markers such as diagnostic results are adjusted corrected and are not lost.

## Rename Symbols

Allow the user to rename a symbol and update all references to the symbol.

Rename a symbol and update all references to the new name

#### Language Server Protocol

In the response to the initialize method, your language server needs to announce that it provides for renaming.

```json
{
    ...
    "capabilities" : {
        "renameProvider" : "true"
        ...
    }
}
```

In addition, your language server needs to respond to the textDocument/rename request.

#### Direct Implementation

```typescript
class GoRenameProvider implements vscode.RenameProvider {
    public provideRenameEdits(
        document: vscode.TextDocument, position: vscode.Position,
        newName: string, token: vscode.CancellationToken):
        Thenable<vscode.WorkspaceEdit> {
    ...
    }
}

export function activate(ctx: vscode.ExtensionContext): void {
    ...
    ctx.subscriptions.push(
        vscode.languages.registerRenameProvider(
            GO_MODE, new GoRenameProvider()));
    ...
}
```

> Basic
>
> Don't provide rename support.

> Advanced
>
> Return the list of all workspace edits that need to be performed, for example all edits across all files that contain references to the symbol.
