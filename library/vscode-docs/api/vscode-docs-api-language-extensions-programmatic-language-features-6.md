---
title: "Programmatic Language Features: Show Code Completion Proposals"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/language-extensions/programmatic-language-features.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Programmatic Language Features: Show Code Completion Proposals."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-programmatic-language-features.md
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-programmatic-language-features-5.md
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-programmatic-language-features-7.md
---

# Programmatic Language Features

> Source: https://code.visualstudio.com/api/language-extensions/programmatic-language-features.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Programmatic Language Features: Show Code Completion Proposals.

## Show Code Completion Proposals

Code completions provide context-sensitive suggestions to the user.

Code Completion prompting variable, method, and parameter names while writing code

#### Language Server Protocol

In the response to the initialize method, your language server needs to announce that it provides completions and whether or not it supports the completionItem\resolve method to provide additional information for the computed completion items.

```json
{
    ...
    "capabilities" : {
        "completionProvider" : {
            "resolveProvider": "true",
            "triggerCharacters": [ '.' ]
        }
        ...
    }
}
```

#### Direct Implementation

```typescript
class GoCompletionItemProvider implements vscode.CompletionItemProvider {
    public provideCompletionItems(
        document: vscode.TextDocument, position: vscode.Position, token: vscode.CancellationToken):
        Thenable<vscode.CompletionItem[]> {
    ...
    }
}

export function activate(ctx: vscode.ExtensionContext): void {
    ...
    ctx.subscriptions.push(
        vscode.languages.registerCompletionItemProvider(
            GO_MODE, new GoCompletionItemProvider(), '.', '\"'));
    ...
}
```

You can explore a complete example in the [completions sample extension](https://github.com/microsoft/vscode-extension-samples/tree/main/completions-sample).

> Basic
>
> You don't support resolve providers.

> Advanced
>
> You support resolve providers that compute additional information for completion proposal the user selects. This information is displayed along-side the selected item.

## Show Inline Completions

Inline completions present multi-token suggestions directly in the editor (_ghost text_).

Inline Completions suggesting code as ghost text while writing code

#### Direct Implementation

```ts
vscode.languages.registerInlineCompletionItemProvider({ language: 'javascript' }, {
    provideInlineCompletionItems(document, position, context, token) {
        const result: vscode.InlineCompletionList = {
            items: [],
            commands: [],
        };

        ...

        return result;
    }
});
```

You can explore a complete example in the [inline completions sample extension](https://github.com/microsoft/vscode-extension-samples/blob/main/inline-completions).

> Basic
>
> Return inline completions only for a well-known list of patterns based on the current line content, for specific languages.

> Advanced
>
> Return inline completions based on content in the whole document or workspace and more complex patterns.

## Show Hovers

Hovers show information about the symbol/object that's below the mouse cursor. This is usually the type of the symbol and a description.

Showing details about a workspace and a method when hovering over them

#### Language Server Protocol

In the response to the initialize method, your language server needs to announce that it provides hovers.

```json
{
    ...
    "capabilities" : {
        "hoverProvider" : "true",
        ...
    }
}
```

In addition, your language server needs to respond to the textDocument/hover request.

#### Direct Implementation

```typescript
class GoHoverProvider implements HoverProvider {
    public provideHover(
        document: TextDocument, position: Position, token: CancellationToken):
        Thenable<Hover> {
    ...
    }
}

export function activate(ctx: vscode.ExtensionContext): void {
    ...
    ctx.subscriptions.push(
        vscode.languages.registerHoverProvider(
            GO_MODE, new GoHoverProvider()));
    ...
}
```

> Basic
>
> Show type information and include documentation if available.

> Advanced
>
> Colorize method signatures in the same style you colorize the code.
