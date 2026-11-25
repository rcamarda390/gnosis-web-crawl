---
title: "Working with JavaScript: Type checking JavaScript (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/nodejs/working-with-javascript.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Working with JavaScript: Type checking JavaScript (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-working-with-javascript.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-working-with-javascript-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-working-with-javascript-5.md
---

# Working with JavaScript

> Source: https://code.visualstudio.com/docs/nodejs/working-with-javascript.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Working with JavaScript: Type checking JavaScript (cont. 1).

## Type checking JavaScript (cont. 1)

```js
let easy = 'abc'
// @ts-ignore
easy = 123 // no error
```

Using jsconfig or tsconfig

To enable type checking for JavaScript files that are part of a jsconfig.json or tsconfig.json, add "checkJs": true to the project's compiler options:

jsconfig.json:

```json
{
    "compilerOptions": {
        "checkJs": true
    },
    "exclude": [
        "node_modules",
        "**/node_modules/*"
    ]
}
```

tsconfig.json:

```json
{
    "compilerOptions": {
        "allowJs": true,
        "checkJs": true
    },
    "exclude": [
        "node_modules",
        "**/node_modules/*"
    ]
}
```

This enables type checking for all JavaScript files in the project. You can use // @ts-nocheck to disable type checking per file.

JavaScript type checking requires TypeScript 2.3. If you are unsure what version of TypeScript is currently active in your workspace, run the TypeScript: Select TypeScript Version command to check. You must have a .js/.ts file open in the editor to run this command. If you open a TypeScript file, the version appears in the lower right corner.

## Global variables and type checking

Let's say that you are working in legacy JavaScript code that uses global variables or non-standard DOM APIs:

```ts
window.onload = function() {
    if (window.webkitNotifications.requestPermission() === CAN_NOTIFY) {
        window.webkitNotifications.createNotification(null, 'Woof!', '🐶').show()
    } else {
        alert('Could not notify')
    }
}
```

If you try to use // @ts-check with the above code, you'll see a number of errors about the use of global variables:

1. Line 2 - Property 'webkitNotifications' does not exist on type 'Window'.
2. Line 2 - Cannot find name 'CAN_NOTIFY'.
3. Line 3 - Property 'webkitNotifications' does not exist on type 'Window'.

If you want to continue using // @ts-check but are confident that these are not actual issues with your application, you have to let TypeScript know about these global variables.

To start, create a jsconfig.json at the root of your project:

```json
{
    "compilerOptions": { },
    "exclude": [
        "node_modules",
        "**/node_modules/*"
    ]
}
```

Then reload VS Code to make sure the change is applied. The presence of a jsconfig.json lets TypeScript know that your Javascript files are part of a larger project.

Now create a globals.d.ts file somewhere your workspace:

```ts
interface Window {
    webkitNotifications: any;
}

declare var CAN_NOTIFY: number;
```

d.ts files are type declarations. In this case, globals.d.ts lets TypeScript know that a global CAN_NOTIFY exists and that a webkitNotifications property exists on window. You can read more about writing d.ts in the [TypeScript documentation](https://www.typescriptlang.org/docs/handbook/declaration-files/introduction.html). d.ts files do not change how JavaScript is evaluated, they are used only for providing better JavaScript language support.
