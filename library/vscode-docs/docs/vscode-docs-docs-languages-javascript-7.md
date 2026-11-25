---
title: "JavaScript in Visual Studio Code: Frequently asked questions (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/javascript.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use JavaScript in Visual Studio Code: Frequently asked questions (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-javascript.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-javascript-6.md
---

# JavaScript in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/javascript.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use JavaScript in Visual Studio Code: Frequently asked questions (cont. 1).

## Frequently asked questions (cont. 1)

When you want to use ES6 style imports but some type declaration (typings) files do not yet use ES6 style exports, then set the [TypeScript compiler option](https://www.typescriptlang.org/docs/handbook/compiler-options.html) allowSyntheticDefaultImports to true.

```json
{
    "compilerOptions": {
        "module": "CommonJS",
        "target": "ES6",
        // This is the line you want to add
        "allowSyntheticDefaultImports": true
    },
    "exclude": [
        "node_modules",
        "**/node_modules/*"
    ]
}
```

</details>

<details>
<summary>Can I debug minified/uglified JavaScript?</summary>

Yes, you can. You can see this working using JavaScript source maps in the [Node.js Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md) topic.

</details>

<details>
<summary>How do I disable Syntax Validation when using non-ES6 constructs?</summary>

Some users want to use syntax constructs like the proposed pipeline (|>) operator. However, these are currently not supported by VS Code's JavaScript language service and are flagged as errors. For users who still want to use these future features, we provide the setting(js/ts.validate.enable) [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

With js/ts.validate.enable: false, you disable all built-in syntax checking. If you do this, we recommend that you use a linter like [ESLint](https://eslint.org) to validate your source code.

</details>

<details>
<summary>Can I use other JavaScript tools like Flow?</summary>

Yes, but some of [Flow's](https://flow.org) language features such as type and error checking may interfere with VS Code's built-in JavaScript support. To learn how to disable VS Code's built-in JavaScript support, see [Disable JavaScript support](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-working-with-javascript.md).

</details>
