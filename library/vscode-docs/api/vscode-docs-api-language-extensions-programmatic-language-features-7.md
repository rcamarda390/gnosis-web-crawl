---
title: "Programmatic Language Features: Help With Function and Method Signatures"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/language-extensions/programmatic-language-features.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Programmatic Language Features: Help With Function and Method Signatures."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-programmatic-language-features.md
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-programmatic-language-features-6.md
  - by-subject/vscode-docs/api/vscode-docs-api-language-extensions-programmatic-language-features-8.md
---

# Programmatic Language Features

> Source: https://code.visualstudio.com/api/language-extensions/programmatic-language-features.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Programmatic Language Features: Help With Function and Method Signatures.

## Help With Function and Method Signatures

When the user enters a function or method, display information about the function/method that is being called.

Showing information about the getPackageInfo method including the necessary parameters

#### Language Server Protocol

In the response to the initialize method, your language server needs to announce that it provides signature help.

```json
{
    ...
    "capabilities" : {
        "signatureHelpProvider" : {
            "triggerCharacters": [ '(' ]
        }
        ...
    }
}
```

In addition, your language server needs to respond to the textDocument/signatureHelp request.

#### Direct Implementation

```typescript
class GoSignatureHelpProvider implements SignatureHelpProvider {
    public provideSignatureHelp(
        document: TextDocument, position: Position, token: CancellationToken):
        Promise<SignatureHelp> {
    ...
    }
}

export function activate(ctx: vscode.ExtensionContext): void {
    ...
    ctx.subscriptions.push(
        vscode.languages.registerSignatureHelpProvider(
            GO_MODE, new GoSignatureHelpProvider(), '(', ','));
    ...
}
```

> Basic
>
> Ensure that the signature help contains the documentation of the parameters of the function or method.

> Advanced
>
> Nothing additional.

## Show Definitions of a Symbol

Allow the user to see the definition of variables/functions/methods right where the variables/functions/methods are being used.

Screenshot showing how to right-click a variable, function, or method and select "Go to Definition" to jump to the definition.

#### Language Server Protocol

In the response to the initialize method, your language server needs to announce that it provides goto-definition locations.

```json
{
    ...
    "capabilities" : {
        "definitionProvider" : "true"
        ...
    }
}
```

In addition, your language server needs to respond to the textDocument/definition request.

#### Direct Implementation

```typescript
class GoDefinitionProvider implements vscode.DefinitionProvider {
    public provideDefinition(
        document: vscode.TextDocument, position: vscode.Position, token: vscode.CancellationToken):
        Thenable<vscode.Location> {
    ...
    }
}

export function activate(ctx: vscode.ExtensionContext): void {
    ...
    ctx.subscriptions.push(
        vscode.languages.registerDefinitionProvider(
            GO_MODE, new GoDefinitionProvider()));
    ...
}
```

> Basic
>
> If a symbol is ambivalent, you can show multiple definitions.

> Advanced
>
> Nothing additional.

## Find All References to a Symbol

Allow the user to see all the source code locations where a certain variable/function/method/symbol is being used.

Screenshot showing how to right-click and select "Find All References" to highlight all the locations where that symbol is used.

#### Language Server Protocol

In the response to the initialize method, your language server needs to announce that it provides symbol reference locations.

```json
{
    ...
    "capabilities" : {
        "referencesProvider" : "true"
        ...
    }
}
```

In addition, your language server needs to respond to the textDocument/references request.

#### Direct Implementation

```typescript
class GoReferenceProvider implements vscode.ReferenceProvider {
    public provideReferences(
        document: vscode.TextDocument, position: vscode.Position,
        options: { includeDeclaration: boolean }, token: vscode.CancellationToken):
        Thenable<vscode.Location[]> {
    ...
    }
}

export function activate(ctx: vscode.ExtensionContext): void {
    ...
    ctx.subscriptions.push(
        vscode.languages.registerReferenceProvider(
            GO_MODE, new GoReferenceProvider()));
    ...
}
```

> Basic
>
> Return the location (resource URI and range) for all references.

> Advanced
>
> Nothing additional.
