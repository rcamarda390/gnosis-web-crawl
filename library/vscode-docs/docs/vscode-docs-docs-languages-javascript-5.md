---
title: "JavaScript in Visual Studio Code: Inlay hints"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/javascript.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use JavaScript in Visual Studio Code: Inlay hints."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-javascript.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-javascript-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-javascript-6.md
---

# JavaScript in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/javascript.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use JavaScript in Visual Studio Code: Inlay hints.

## Inlay hints

Inlay hints add additional inline information to source code to help you understand what the code does.

Parameter name inlay hints show the names of parameters in function calls:

Parameter name inlay hints

This can help you understand the meaning of each argument at a glance, which is especially helpful for functions that take Boolean flags or have parameters that are easy to mix up.

To enable parameter name hints, set js/ts.inlayHints.parameterNames.enabled. There are three possible values:

* none — Disable parameter inlay hints.
* literals — Only show inlay hints for literals (string, number, Boolean).
* all — Show inlay hints for all arguments.

Variable type inlay hints show the types of variables that don't have explicit type annotations.

Setting: setting(js/ts.inlayHints.variableTypes.enabled)

Variable type inlay hints

Property type inlay hints show the type of class properties that don't have an explicit type annotation.

Setting: setting(js/ts.inlayHints.propertyDeclarationTypes.enabled)

Property type inlay hints

Parameter type hints  show the types of implicitly typed parameters.

Setting: setting(js/ts.inlayHints.parameterTypes.enabled)

Parameter type inlay hints

Return type inlay hints show the return types of functions that don't have an explicit type annotation.

Setting: setting(js/ts.inlayHints.functionLikeReturnTypes.enabled)

Return type inlay hints

## References CodeLens

The JavaScript references CodeLens displays an inline count of reference for classes, methods, properties, and exported objects:

JavaScript references CodeLens

To enable the references CodeLens, set "js/ts.referencesCodeLens.enabled" to true.

Click on the reference count to quickly browse a list of references:

JavaScript references CodeLens peek

## Linters

[Linters](https://en.wikipedia.org/wiki/Lint_%28software%29) provides warnings for suspicious looking code. While VS Code does not include a built-in JavaScript linter, many JavaScript linter [extensions](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md) are available in the marketplace.

<div class="marketplace-extensions-javascript-linters-curated"></div>

> [!TIP]
> This list is dynamically queried from the [Visual Studio Marketplace](https://marketplace.visualstudio.com). Read the description and reviews to decide if the extension is right for you.

## Type checking

You can leverage some of TypeScript's advanced type checking and error reporting functionality in regular JavaScript files too. This is a great way to catch common programming mistakes. These type checks also enable some exciting Quick Fixes for JavaScript, including Add missing import and Add missing property.

<video src="images/javascript/checkjs-example.mp4" title="Video showing Using type checking and Quick Fixes in a JavaScript file." autoplay loop controls muted></video>

TypeScript tried to infer types in .js files the same way it does in .ts files. When types cannot be inferred, they can be specified explicitly with JSDoc comments. You can read more about how TypeScript uses JSDoc for JavaScript type checking in [Working with JavaScript](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-working-with-javascript.md).

Type checking of JavaScript is optional and opt-in. Existing JavaScript validation tools such as ESLint can be used alongside built-in type checking functionality.

## Debugging

VS Code comes with great debugging support for JavaScript. Set breakpoints, inspect objects, navigate the call stack, and execute code in the Debug Console. See the [Debugging topic](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) to learn more.

### Debug client side

You can debug your client-side code using a browser debugger such as our built-in debugger for Edge and Chrome, or the [Debugger for Firefox](https://marketplace.visualstudio.com/items?itemName=hbenl.vscode-firefox-debug).

### Debug server side

Debug Node.js in VS Code using the built-in debugger. Setup is easy and there is a [Node.js debugging tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-tutorial.md) to help you.

<video src="images/javascript/debug_data_inspection.mp4" title="Video showing debug data inspection." autoplay loop controls muted></video>
