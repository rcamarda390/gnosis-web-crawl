---
title: "TypeScript tutorial in Visual Studio Code: Debugging"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/typescript/typescript-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use TypeScript tutorial in Visual Studio Code: Debugging."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-tutorial.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-tutorial-2.md
---

# TypeScript tutorial in Visual Studio Code

> Source: https://code.visualstudio.com/docs/typescript/typescript-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use TypeScript tutorial in Visual Studio Code: Debugging.

## Debugging

VS Code has built-in support for TypeScript debugging. To support debugging TypeScript in combination with the executing JavaScript code, VS Code relies on [source maps](https://firefox-source-docs.mozilla.org/devtools-user/debugger/how_to/use_a_source_map/index.html) for the debugger to map between the original TypeScript source code and the running JavaScript. You can create source maps during the build by setting "sourceMap": true in your tsconfig.json.

```json
{
    "compilerOptions": {
        "target": "ES5",
        "module": "CommonJS",
        "outDir": "out",
        "sourceMap": true
    }
}
```

Rebuild by running tsc and you should now have a helloworld.js.map in the out directory next to helloworld.js.

With helloworld.ts open in the editor, press kb(workbench.action.debug.start). If you have other debugger extensions installed, you need to select Node.js from the dropdown.

The debugger will start a session, run your code, and display the "Hello World" message in the Debug console panel.

debug console output

In helloworld.ts, set a breakpoint by clicking on the left gutter of the editor. You will see a red circle if the breakpoint is set. Press kb(workbench.action.debug.start) again. Execution will stop when the breakpoint is hit and you'll be able to see debugging information such as variable values and the call stack in the Run and Debug view (kb(workbench.view.debug)).

debug breakpoint

See [Debugging TypeScript](by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-debugging.md) to learn more about VS Code's built-in debugging support for TypeScript and how you can configure the debugger for your project scenarios.

## Next steps

This tutorial was a quick introduction to using VS Code for TypeScript development. Read on to learn more about using VS Code's compiling and debugging support for TypeScript:

* [Transpiling TypeScript](by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-transpiling.md) - Use VS Code's powerful task system for compiling TypeScript.
* [Editing TypeScript](by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-editing.md) - Specific editing features for TypeScript.
* [Refactoring TypeScript](by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-refactoring.md) - Useful refactorings from the TypeScript language service.
* [Debugging TypeScript](by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-debugging.md) - Configure the debugger for your TypeScript project.

## Common questions

### Cannot launch program because corresponding JavaScript cannot be found

You've likely not set "sourceMap": true in your tsconfig.json and the VS Code Node.js debugger can't map your TypeScript source code to the running JavaScript. Turn on source maps and rebuild your project.
