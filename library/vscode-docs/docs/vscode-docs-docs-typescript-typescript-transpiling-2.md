---
title: "Transpiling TypeScript: Step 2: Run the TypeScript build"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/typescript/typescript-transpiling.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Transpiling TypeScript: Step 2: Run the TypeScript build."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-transpiling.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-transpiling-3.md
---

# Transpiling TypeScript

> Source: https://code.visualstudio.com/docs/typescript/typescript-transpiling.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Transpiling TypeScript: Step 2: Run the TypeScript build.

## Step 2: Run the TypeScript build

Execute Run Build Task (kb(workbench.action.tasks.build)) from the global Terminal menu. If you created a tsconfig.json file in the earlier section, this should present the following picker:

TypeScript Build

Select the tsc: build entry. This will produce a HelloWorld.js and HelloWorld.js.map file in the workspace.

If you selected tsc: watch, the TypeScript compiler watches for changes to your TypeScript files and runs the transpiler on each change.

Under the covers, we run the TypeScript compiler as a task. The command we use is: tsc -p .

## Step 3: Make the TypeScript Build the default

You can also define the TypeScript build task as the default build task so that it is executed directly when triggering Run Build Task (kb(workbench.action.tasks.build)). To do so, select Configure Default Build Task from the global Terminal menu. This shows you a picker with the available build tasks. Select TypeScript tsc: build, which generates the following tasks.json file in a .vscode folder:

```ts
{
    // See https://go.microsoft.com/fwlink/?LinkId=733558
    // for the documentation about the tasks.json format
    "version": "2.0.0",
    "tasks": [
        {
            "type": "typescript",
            "tsconfig": "tsconfig.json",
            "problemMatcher": [
                "$tsc"
            ],
            "group": {
                "kind": "build",
                "isDefault": true
            }
        }
    ]
}
```

Notice that the task has a group JSON object that sets the task kind to build and makes it the default. Now when you select the Run Build Task command or press (kb(workbench.action.tasks.build)), you are not prompted to select a task and your compilation starts.

> Tip: You can also run the program using VS Code's Run/Debug feature. Details about running and debugging Node.js applications in VS Code can be found in the [Node.js tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-tutorial.md)

## Step 4: Reviewing build issues

The VS Code task system can also detect build issues through a [problem matcher](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md). A problem matcher parses build output based on the specific build tool and provides integrated issue display and navigation. VS Code ships with many problem matchers and $tsc seen above in tasks.json is the problem matcher for TypeScript compiler output.

As an example, if there was a simple error (extra 'g' in console.log) in our TypeScript file, we may get the following output from tsc:

    HelloWorld.ts(3,17): error TS2339: Property 'logg' does not exist on type 'Console'.

This would show up in the terminal panel (kb(workbench.action.terminal.toggleTerminal)) and selecting the Tasks - build tsconfig.json in the terminal view dropdown.

You can see the error and warning counts in the Status Bar. Click on the error and warnings icon to get a list of the problems and navigate to them.

Error in Status Bar

You can also use the keyboard to open the list kb(workbench.actions.view.problems).

>Tip: Tasks offer rich support for many actions. Check the [Tasks](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md) topic for more information on how to configure them.

## JavaScript source map support

TypeScript debugging supports JavaScript source maps. To generate source maps for your TypeScript files, compile with the --sourcemap option or set the sourceMap property in the tsconfig.json file to true.

In-lined source maps (a source map where the content is stored as a data URL instead of a separate file) are also supported, although in-lined source is not yet supported.

## Output location for generated files

Having the generated JavaScript file in the same folder at the TypeScript source will quickly get cluttered on larger projects. You can specify the output directory for the compiler with the outDir attribute.

```json
{
    "compilerOptions": {
        "target": "ES5",
        "module": "CommonJS",
        "outDir": "out"
    }
}
```
