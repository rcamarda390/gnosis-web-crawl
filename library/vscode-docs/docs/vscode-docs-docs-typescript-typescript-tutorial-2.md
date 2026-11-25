---
title: "TypeScript tutorial in Visual Studio Code: tsconfig.json"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/typescript/typescript-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use TypeScript tutorial in Visual Studio Code: tsconfig.json."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-tutorial.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-tutorial-3.md
---

# TypeScript tutorial in Visual Studio Code

> Source: https://code.visualstudio.com/docs/typescript/typescript-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use TypeScript tutorial in Visual Studio Code: tsconfig.json.

## tsconfig.json

So far in this tutorial, you have been relying on the TypeScript compiler's default behavior to compile your TypeScript source code. You can modify the TypeScript compiler options by adding a tsconfig.json file that defines the TypeScript [project settings](https://www.typescriptlang.org/docs/handbook/tsconfig-json.html) such as the [compiler options](https://www.typescriptlang.org/docs/handbook/compiler-options.html) and the files that should be included.

Important: To use tsconfig.json for the rest of this tutorial, invoke tsc without input files. The TypeScript compiler knows to look at your tsconfig.json for project settings and compiler options.

Add a simple tsconfig.json that set the options to compile to ES5 and use CommonJS [modules](https://wiki.commonjs.org/wiki/Modules/1.0).

```json
{
    "compilerOptions": {
        "target": "ES5",
        "module": "CommonJS"
    }
}
```

When editing tsconfig.json, IntelliSense (kb(editor.action.triggerSuggest)) will help you along the way.

tsconfig.json IntelliSense

By default, TypeScript includes all the .ts files in the current folder and subfolders if the files attribute isn't included, so we don't need to list helloworld.ts explicitly.

### Change the build output

Having the generated JavaScript file in the same folder as the TypeScript source will quickly get cluttered on larger projects, so you can specify the output directory for the compiler with the outDir attribute.

```json
{
    "compilerOptions": {
        "target": "ES5",
        "module": "CommonJS",
        "outDir": "out"
    }
}
```

Delete helloworld.js and run the command tsc with no options. You will see that helloworld.js is now placed in the out directory.

See [Transpiling TypeScript](by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-transpiling.md) to learn about other features of the TypeScript language service and how to use tasks to run your builds directly from VS Code.

## Error checking

TypeScript helps you avoid common programming mistakes through strong type checking. For example, if you assign a number to message, the TypeScript compiler will complain with 'error TS2322: Type '2' is not assignable to type 'string'.  You can see type checking errors in VS Code both in the editor (red squiggles with hover information) and the Problems panel (kb(workbench.actions.view.problems)). The [ts] prefix lets you know this error is coming from the TypeScript language service.

incorrect type error

## Quick Fixes

The TypeScript language service has a powerful set of diagnostics to find common coding issues. For example, it can analyze your source code and detect unreachable code which is displayed as dimmed in the editor. If you hover over the line of source code, you'll see a hover explaining and if you place your cursor on the line, you'll get a Quick Fix light bulb.

unreachable code detected

Clicking on the light bulb or pressing kb(editor.action.quickFix) brings up the Quick Fix menu where you can select the Remove unreachable code fix.

Additionally, Code Action Widget: Include Nearby Quick Fixes (editor.codeActionWidget.includeNearbyQuickFixes) is a setting that is enabled on default, which will activate the nearest Quick Fix in a line from kb(editor.action.quickFix) (command ID editor.action.quickFix), no matter where your cursor is in that line.

The command highlights the source code that will be refactored or fixed with Quick Fixes. Normal Code Actions and non-fix refactorings can still be activated at the cursor location.
