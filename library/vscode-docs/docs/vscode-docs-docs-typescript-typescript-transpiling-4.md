---
title: "Transpiling TypeScript: Using the workspace version of TypeScript"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/typescript/typescript-transpiling.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Transpiling TypeScript: Using the workspace version of TypeScript."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-transpiling.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-transpiling-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-transpiling-5.md
---

# Transpiling TypeScript

> Source: https://code.visualstudio.com/docs/typescript/typescript-transpiling.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Transpiling TypeScript: Using the workspace version of TypeScript.

## Using the workspace version of TypeScript

If your workspace has a specific TypeScript version, you can switch between the workspace version of TypeScript and the version that VS Code uses by default by opening a TypeScript or JavaScript file and clicking on the TypeScript version number in the Status Bar. A message box will appear asking you which version of TypeScript VS Code should use:

TypeScript version selector

Use this to switch between the version of TypeScript that comes with VS Code and the version of TypeScript in your workspace. You can also trigger the TypeScript version selector with the TypeScript: Select TypeScript Version command.

VS Code will automatically detect workspace versions of TypeScript that are installed under node_modules in the root of your workspace. You can also explicitly tell VS Code which version of TypeScript to use by configuring the js/ts.tsdk.path in your user or workspace [settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md). The js/ts.tsdk.path setting should point to a directory containing the TypeScript tsserver.js file. You can find the TypeScript installation location using npm list -g typescript. The tsserver.js file is usually in the lib folder.

For example:

```json
{
   "js/ts.tsdk.path": "/usr/local/lib/node_modules/typescript/lib"
}
```

>Tip: To get a specific TypeScript version, specify @version during npm install. For example, for TypeScript 3.6.0, you would use npm install --save-dev typescript@3.6.0. To preview the next version of TypeScript, run npm install --save-dev typescript@next.

Note that while js/ts.tsdk.path points to the lib directory inside of typescript in these examples, the typescript directory must be a full TypeScript install that contains the TypeScript package.json file.

You can also tell VS Code to use a specific version of TypeScript in a particular workspace by adding a js/ts.tsdk.path workspace setting pointing to the directory of the tsserver.js file:

```json
{
   "js/ts.tsdk.path": "./node_modules/typescript/lib"
}
```

## Using the workspace version of TypeScript (cont. 1)

The js/ts.tsdk.path workspace setting only tells VS Code that a workspace version of TypeScript exists. To actually start using the workspace version for IntelliSense, you must run the TypeScript: Select TypeScript Version command and select the workspace version.

## Using TypeScript nightly builds

The simplest way to try out the latest TypeScript features in VS Code is to install the [JavaScript and TypeScript Nightly extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-typescript-next).

This extension automatically replaces VS Code's built-in TypeScript version with the latest TypeScript nightly build. Just make sure you switch back to using VS Code's TypeScript version if you've configured your TypeScript version with the TypeScript: Select TypeScript Version command.

## Mixed TypeScript and JavaScript projects

It is possible to have mixed TypeScript and JavaScript projects. To enable JavaScript inside a TypeScript project, you can set the allowJs property to true in the tsconfig.json.

>Tip: The tsc compiler does not detect the presence of a jsconfig.json file automatically. Use the –p argument to make tsc use your jsconfig.json file, e.g. tsc -p jsconfig.json.
