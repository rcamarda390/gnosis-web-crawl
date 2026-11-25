---
title: "JavaScript in Visual Studio Code: Popular extensions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/javascript.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use JavaScript in Visual Studio Code: Popular extensions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-javascript.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-javascript-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-javascript-7.md
---

# JavaScript in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/javascript.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use JavaScript in Visual Studio Code: Popular extensions.

## Popular extensions

VS Code ships with excellent support for JavaScript but you can additionally install debuggers, snippets, linters, and other JavaScript tools through [extensions](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md).

<div class="marketplace-extensions-javascript-curated"></div>

> [!TIP]
> The extensions shown above are dynamically queried. Click on an extension tile above to read the description and reviews to decide which extension is best for you. See more in the [Marketplace](https://marketplace.visualstudio.com).

## Next steps

Read on to find out about:

* [Working with JavaScript](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-working-with-javascript.md) - More detailed information about VS Code's JavaScript support and how to troubleshoot common issues.
* [jsconfig.json](https://code.visualstudio.com/docs/languages/jsconfig.md) - Detailed description of the jsconfig.json project file.
* [IntelliSense](by-subject/vscode-docs/docs/vscode-docs-docs-editing-intellisense.md) - Learn more about IntelliSense and how to use it effectively for your language.
* [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) - Learn how to set up debugging for your application.
* [Node.js](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-tutorial.md) - A walkthrough to create an Express Node.js application.
* [TypeScript](by-subject/vscode-docs/docs/vscode-docs-docs-languages-typescript.md) - VS Code has great support for TypeScript, which brings structure and strong typing to your JavaScript code.

## Frequently asked questions

<details>
<summary>Does VS Code support JSX and React Native?</summary>

VS Code supports JSX and React Native. You will get IntelliSense for React/JSX and React Native from automatically downloaded type declaration (typings) files from the [npmjs](https://www.npmjs.com) type declaration file repository. Additionally, you can install the popular [React Native extension](https://marketplace.visualstudio.com/items?itemName=vsmobile.vscode-react-native) from  the Marketplace.

To enable ES6 import statements for React Native, you need to set the allowSyntheticDefaultImports compiler option to true. This tells the compiler to create synthetic default members and you get IntelliSense. React Native uses Babel behind the scenes to create the proper run-time code with default members. If you also want to do debugging of React Native code, you can install the [React Native Extension](https://marketplace.visualstudio.com/items?itemName=vsmobile.vscode-react-native).

</details>

<details>
<summary>Does VS Code support the Dart programming language and the Flutter framework?</summary>

Yes, there are VS Code extensions for both [Dart](https://marketplace.visualstudio.com/items?itemName=Dart-Code.dart-code) and [Flutter](https://marketplace.visualstudio.com/items?itemName=Dart-Code.flutter) development. You can learn more at the [Flutter.dev](https://flutter.dev/docs/development/tools/vs-code) documentation.

</details>

<details>
<summary>IntelliSense is not working for external libraries</summary>

Automatic Type Acquisition works for dependencies downloaded by npm (specified in package.json), Bower (specified in bower.json), and for many of the most common libraries listed in your folder structure (for example jquery-3.1.1.min.js).

ES6 Style imports are not working.
