---
title: "TypeScript in Visual Studio Code: Linters"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/typescript.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use TypeScript in Visual Studio Code: Linters."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-typescript.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-typescript-2.md
---

# TypeScript in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/typescript.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use TypeScript in Visual Studio Code: Linters.

## Linters

[Linters](https://en.wikipedia.org/wiki/Lint_%28software%29) provide warnings for suspicious looking code. While VS Code does not include a built-in TypeScript linter, TypeScript linter [extensions](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md) are available in the Marketplace.

[ESLint](https://eslint.org) is a popular linter, which also supports TypeScript. The [ESLint extension](https://marketplace.visualstudio.com/items?itemName=dbaeumer.vscode-eslint) integrates ESLint into VS Code so you can see linting errors right in the editor and even quickly fix many of them with [Quick Fixes](by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-refactoring.md). The [ESLint plugin guide](https://github.com/typescript-eslint/typescript-eslint/tree/main/packages/eslint-plugin#readme) details how to configure ESLint for your TypeScript projects.

## TypeScript extensions

VS Code provides many features for TypeScript out of the box. In addition to what comes built-in, you can install an extension for greater functionality.

<div class="marketplace-extensions-typescript-curated"></div>

> Tip: Click on an extension tile above to read the description and reviews to decide which extension is best for you. See more in the [Marketplace](https://marketplace.visualstudio.com).

## Next steps

To learn more, see:

* [TypeScript tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-tutorial.md) - Create a simple Hello World TypeScript in VS Code.
* [Editing TypeScript](by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-editing.md) - Specific editing features for TypeScript.
* [Refactoring TypeScript](by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-refactoring.md) - Useful refactorings from the TypeScript language service.
* [Transpiling TypeScript](by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-transpiling.md) - Compile TypeScript to a JavaScript target version.
* [Debugging TypeScript](by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-debugging.md) - Learn about debugging TypeScript both server and client-side with VS Code.

## Common questions

### Can I use the version of TypeScript that ships with VS 2022?

No, the TypeScript language service that ships with Visual Studio 2019 and 2022 isn't compatible with VS Code. You will need to install a separate version of TypeScript from [npm](https://www.npmjs.com/package/typescript).

### How can I use the latest TypeScript beta with VS Code?

The simplest way to try out the latest TypeScript features in VS Code is to install the [JavaScript and TypeScript Nightly extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vscode-typescript-next).

You can also [configure VS Code to use a specific TypeScript version](by-subject/vscode-docs/docs/vscode-docs-docs-typescript-typescript-transpiling.md).
