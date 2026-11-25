---
title: "TypeScript tutorial in Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/typescript/typescript-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use TypeScript tutorial in Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-tutorial-2.md
---

# TypeScript tutorial in Visual Studio Code

> Source: https://code.visualstudio.com/docs/typescript/typescript-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use TypeScript tutorial in Visual Studio Code.

[TypeScript](https://www.typescriptlang.org) is a typed superset of JavaScript that compiles to plain JavaScript. It offers classes, modules, and interfaces to help you build robust components.

## Install the TypeScript compiler

Visual Studio Code includes TypeScript language support but does not include the TypeScript compiler, tsc. You will need to install the TypeScript compiler either globally or in your workspace to transpile TypeScript source code to JavaScript (tsc helloworld.ts).

The easiest way to install TypeScript is through npm, the [Node.js Package Manager](https://www.npmjs.com/). If you have npm installed, you can install TypeScript globally (-g) on your computer by:

```bash
npm install -g typescript
```

You can test your install by checking the version.

```bash
tsc --version
```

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

In VS Code, you can see that you get language features such as syntax highlighting and bracket matching. When you were typing in the editor, you may have noticed IntelliSense, the smart code completions and suggestions provided by VS Code and the TypeScript language server. Below you can see the methods of console

IntelliSense

When you select a method, you then get parameter help and can always get hover information.

parameter help
