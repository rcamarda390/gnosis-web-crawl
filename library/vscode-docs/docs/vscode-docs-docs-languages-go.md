---
title: "Go in Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/go.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Go in Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-go-2.md
---

# Go in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/go.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Go in Visual Studio Code.

Using the Go extension for Visual Studio Code, you get features like IntelliSense, code navigation, symbol search, testing, debugging, and many more that will help you in [Go](https://go.dev/) development.

Go extension banner

You can install the Go extension from the VS Code [Marketplace](https://marketplace.visualstudio.com/items?itemName=golang.go).

Watch ["Getting started with VS Code Go"](https://youtu.be/1MXIGYrMk80) for an explanation of how to build your first Go application using VS Code Go.

This article describes only a subset of the features the Go extension provides. See the extension's [documentation](https://github.com/golang/vscode-go/wiki/features) for the full, up-to-date list of supported features.

## IntelliSense

<video src="images/go/completion-signature-help.mp4" title="Video showing IntelliSense." autoplay loop controls muted></video>

IntelliSense features are provided by the Go language server, [gopls](https://go.dev/s/gopls), maintained by the Go team. You can configure the behavior of gopls using the [gopls settings](https://github.com/golang/vscode-go/wiki/settings#settings-for-gopls).

### Semantic syntax highlighting

For better syntax highlighting than the default TextMate-based syntax highlighting, we recommend enabling [semantic highlighting](by-subject/vscode-docs/api/vscode-docs-api-language-extensions-semantic-highlight-guide.md) by turning on Gopls' ui.semanticTokens setting.

```json
"gopls": { "ui.semanticTokens": true }
```

### Auto completions

As you type in a Go file, you can see IntelliSense providing you with suggested completions. This even works for members in current, imported, and not yet imported packages. Just type any package name followed by ., and you will get suggestions for the corresponding package members.

>Tip: Use kb(editor.action.triggerSuggest) to trigger the suggestions manually.

### Hover information

Hovering on any variable, function, or struct will give you information on that item such as documentation, signature, etc.

### Signature help

When you open the ( while calling a function, a pop-up provides signature help for the function. As you keep typing the parameters, the hint (underline) moves to the next parameter.

>Tip: Use kb(editor.action.triggerParameterHints) to manually trigger the signature help when the cursor is inside the () in the function call.

## Code navigation

Code Navigation features are available in the context menu in the editor.

* Go to Definition kb(editor.action.revealDefinition) - Go to the source code of the type definition.
* Go to Type Definition - Go to the type that defines a symbol.
* Peek Definition kb(editor.action.peekDefinition) - Bring up a Peek window with the type definition.
* Go to References kb(editor.action.goToReferences) - Show all references for the type.
* Show Call Hierarchy kb(editor.showCallHierarchy) - Show all calls from or to a function.
* Go to Implementations kb(editor.action.goToImplementation) - Bring up a Peek window with the list of all implementations of an interface (if triggered with an interface type symbol), or interfaces a type implements (if triggered with a concrete type symbol).
* Find All Implementations - Show all implementation of an interface (if triggered with an interface type symbol), or interfaces a type implements (if triggered with a concrete type symbol).

You can navigate via symbol search using the Go to Symbol commands from the Command Palette (kb(workbench.action.showCommands)).

* Go to Symbol in File - kb(workbench.action.gotoSymbol)
* Go to Symbol in Workspace - kb(workbench.action.showAllSymbols)

You can also navigate back and forth between a Go file and its test implementation using the Go: Toggle Test File command.

## Build and diagnose

The Go language server (gopls) detects build and vet errors found on the workspace. The errors and warnings from running any/all of the above will be shown red/green squiggly lines in the editor. These diagnostics also show up in the Problems panel  (View > Problems).

You can add additional lint checks using the go.lintOnSave setting and configuring your choice of linting tool (staticcheck, golangci-lint, or revive) using the go.lintTool setting.
