---
title: "Transpiling TypeScript: Hiding derived JavaScript files"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/typescript/typescript-transpiling.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Transpiling TypeScript: Hiding derived JavaScript files."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-transpiling.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-transpiling-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-transpiling-4.md
---

# Transpiling TypeScript

> Source: https://code.visualstudio.com/docs/typescript/typescript-transpiling.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Transpiling TypeScript: Hiding derived JavaScript files.

## Hiding derived JavaScript files

When you are working with TypeScript, you often don't want to see generated JavaScript files in the File Explorer or in Search results. VS Code offers filtering capabilities with a files.exclude [workspace setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) and you can easily create an expression to hide those derived files:

**/*.js: { "when": "$(basename).ts" }

This pattern will match on any JavaScript file (**/*.js) but only if a sibling TypeScript file with the same name is present. The File Explorer will no longer show derived resources for JavaScript if they are compiled to the same location.

Hiding derived resources Hiding derived resources

Add the files.exclude setting with a filter in the workspace settings.json file, located in the .vscode folder at the root of the workspace. You can open the workspace settings.json via the Preferences: Open Workspace Settings (JSON) command from the Command Palette (kb(workbench.action.showCommands)).

To exclude JavaScript files generated from both .ts and .tsx source files, use this expression:

```json
"files.exclude": {
    "**/*.js": { "when": "$(basename).ts" },
    "**/**.js": { "when": "$(basename).tsx" }
}
```

This is a bit of a trick. The search [glob pattern](https://code.visualstudio.com/docs/editor/glob-patterns.md) is used as a key. The settings above use two different glob patterns to provide two unique keys but the search will still match the same files.

## Using newer TypeScript versions

VS Code ships with a recent stable version of the TypeScript language service and uses this by default to provide IntelliSense in your workspace. The workspace version of TypeScript is independent of the version of TypeScript you use to compile your *.ts files. You can just use VS Code's built-in TypeScript version for IntelliSense without worry for most common cases, but sometimes you may need to change the version of TypeScript VS Code uses for IntelliSense.

Reasons for doing this include:

* Trying out the latest TypeScript features by switching to the TypeScript nightly build (typescript@next).
* Making sure you are using the same version of TypeScript for IntelliSense that you use to compile your code.

The active TypeScript version and its install location can be displayed in the Status Bar. Select the language bar Status Bar item ({ }), and then select the pin icon for the TypeScript version to keep it visible in the Status Bar.

TypeScript status bar version

You have a few options if you want to change the default version of TypeScript in your workspace:
