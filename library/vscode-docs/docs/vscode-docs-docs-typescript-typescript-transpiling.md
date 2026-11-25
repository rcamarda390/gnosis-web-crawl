---
title: "Transpiling TypeScript"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/typescript/typescript-transpiling.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Transpiling TypeScript."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-transpiling-2.md
---

# Transpiling TypeScript

> Source: https://code.visualstudio.com/docs/typescript/typescript-transpiling.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Transpiling TypeScript.

[TypeScript](https://www.typescriptlang.org) is a typed superset of JavaScript that transpiles to plain JavaScript. It offers classes, modules, and interfaces to help you build robust components.

## Install the TypeScript compiler

Visual Studio Code includes TypeScript language support but does not include the TypeScript compiler, tsc. You will need to install the TypeScript compiler either globally or in your workspace to transpile TypeScript source code to JavaScript (tsc HelloWorld.ts).

The easiest way to install TypeScript is through npm, the [Node.js Package Manager](https://www.npmjs.com/). If you have npm installed, you can install TypeScript globally (-g) on your computer by:

```bash
npm install -g typescript
```

You can test your install by checking the version or help.

```bash
tsc --version
tsc --help
```

Another option is to install the TypeScript compiler locally in your project (npm install --save-dev typescript) and has the benefit of avoiding possible interactions with other TypeScript projects you may have.

### Compiler versus language service

It is important to keep in mind that VS Code's TypeScript language service is separate from your installed TypeScript compiler. You can see the VS Code's TypeScript version in the language Status Bar item when you open a TypeScript file.

TypeScript version displayed in the language status in the Status Bar.

> [!TIP]
> You can pin the TypeScript version to the Status Bar by using the _pin_ icon.

Later in the article, we'll discuss how you can change the version of TypeScript language service that VS Code uses.

## tsconfig.json

Typically the first step in any new TypeScript project is to add a tsconfig.json file. A tsconfig.json file defines the TypeScript [project settings](https://www.typescriptlang.org/docs/handbook/tsconfig-json.html), such as the compiler options and the files that should be included. To do this, open up the folder where you want to store your source and add a new file named tsconfig.json. Once in this file, IntelliSense (kb(editor.action.triggerSuggest)) will help you along the way.

tsconfig.json IntelliSense

A simple tsconfig.json looks like this for ES5, CommonJS [modules](https://wiki.commonjs.org/wiki/Modules/1.0) and source maps:

```json
{
    "compilerOptions": {
        "target": "ES5",
        "module": "CommonJS",
        "sourceMap": true
    }
}
```

Now when you create a .ts file as part of the project we will offer up rich editing experiences and syntax validation.

## Transpile TypeScript into JavaScript

VS Code integrates with tsc through our integrated [task runner](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md). We can use this to transpile .ts files into .js files. Another benefit of using VS Code tasks is that you get integrated error and warning detection displayed in the [Problems](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md) panel. Let's walk through transpiling a simple TypeScript Hello World program.

## Step 1: Create a simple TS file

Open VS Code on an empty folder and create a helloworld.ts file, place the following code in that file...

```typescript
let message : string = "Hello World";
console.log(message);
```

To test that you have the TypeScript compiler tsc installed correctly and a working Hello World program, open a terminal and type tsc helloworld.ts. You can use the Integrated Terminal (kb(workbench.action.terminal.toggleTerminal)) directly in VS Code.

You should now see the transpiled helloworld.js JavaScript file, which you can run if you have [Node.js](https://nodejs.org) installed, by typing node helloworld.js.

build and run Hello World
