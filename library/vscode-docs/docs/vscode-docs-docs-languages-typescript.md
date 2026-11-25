---
title: "TypeScript in Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/typescript.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use TypeScript in Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-typescript-2.md
---

# TypeScript in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/typescript.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use TypeScript in Visual Studio Code.

[TypeScript](https://www.typescriptlang.org) is a typed superset of JavaScript that compiles to plain JavaScript. It offers classes, modules, and interfaces to help you build robust components.

Working with TypeScript in Visual Studio Code

## Installing the TypeScript compiler

Visual Studio Code includes TypeScript language support but does not include the TypeScript compiler, tsc. You will need to install the TypeScript compiler either globally or in your workspace to transpile TypeScript source code to JavaScript (tsc HelloWorld.ts).

The easiest way to install TypeScript is through npm, the [Node.js Package Manager](https://www.npmjs.com/). If you have npm installed, you can install TypeScript globally (-g) on your computer by:

```bash
npm install -g typescript
```

You can test your install by checking the version.

```bash
tsc --version
```

Another option is to install the TypeScript compiler locally in your project (npm install --save-dev typescript) and has the benefit of avoiding possible interactions with other TypeScript projects you may have.

## Hello World

Let's start with a simple Hello World Node.js example. Create a new folder HelloWorld and launch VS Code.

```bash
mkdir HelloWorld
cd HelloWorld
code .
```

From the File Explorer, create a new file called helloworld.ts.

create new file

Now add the following TypeScript code. You'll notice the TypeScript keyword let and the string type declaration.

```typescript
let message : string = "Hello World";
console.log(message);
```

To compile your TypeScript code, you can open the [Integrated Terminal](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md) (kb(workbench.action.terminal.toggleTerminal)) and type tsc helloworld.ts. This will compile and create a new helloworld.js JavaScript file.

compiled hello world

If you have Node.js installed, you can run node helloworld.js.

run hello world

If you open helloworld.js, you'll see that it doesn't look very different from helloworld.ts. The type information has been removed and let is now var.

```javascript
var message = "Hello World";
console.log(message);
```

## IntelliSense

IntelliSense shows you intelligent code completion, hover information, and signature help so that you can write code more quickly and correctly.

TypeScript small completions for String type

VS Code provides IntelliSense for individual TypeScript files as well as TypeScript tsconfig.json projects.

### Hover information

Hover over a TypeScript symbol to quickly see its type information and relevant documentation:

Hover for a lodash function

You can also show the hover information at the current cursor position with the kb(editor.action.showHover) keyboard shortcut.

### Signature help

As you write a TypeScript function call, VS Code shows information about the function signature and highlights the parameter that you are currently completing:

Signature help for the lodash capitalize function

Signature help is shown automatically when you type a ( or , within a function call. Use kb(editor.action.triggerParameterHints)  to manually trigger signature help.

## Snippets

In addition to smart code completions, VS Code also includes basic TypeScript [snippets](by-subject/vscode-docs/docs/vscode-docs-docs-editing-userdefinedsnippets.md) that are suggested as you type.

TypeScript 'for' snippet suggestions

You can install extensions to get additional snippets or define your own snippets for TypeScript. See [User Defined Snippets](by-subject/vscode-docs/docs/vscode-docs-docs-editing-userdefinedsnippets.md) for more information.

> Tip: You can disable snippets by setting setting(editor.snippetSuggestions) to "none" in your [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) file. If you'd like to see snippets, you can specify the order relative to suggestions; at the top ("top"), at the bottom ("bottom"), or inlined ordered alphabetically ("inline"). The default is "inline".
