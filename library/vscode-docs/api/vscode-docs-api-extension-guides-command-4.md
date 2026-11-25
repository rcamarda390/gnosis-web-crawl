---
title: "Commands: Using a custom when clause context"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/command.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Commands: Using a custom when clause context."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-command.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-command-3.md
---

# Commands

> Source: https://code.visualstudio.com/api/extension-guides/command.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Commands: Using a custom when clause context.

## Using a custom when clause context

If you are authoring your own VS Code extension and need to enable/disable commands, menus, or views by using a when clause context and none of the existing keys suit your needs, then you can add your own context.

The first example below sets the key myExtension.showMyCommand to true, which you can use in enablement of commands or with the when property. The second example stores a value that you could use with a when clause to check if the number of cool open things is greater than 2.

```js
vscode.commands.executeCommand('setContext', 'myExtension.showMyCommand', true);

vscode.commands.executeCommand('setContext', 'myExtension.numberOfCoolOpenThings', 2);
```

## Naming conventions

When creating commands, you should follow these naming conventions:

- Command title
  - Use title-style capitalization. Don't capitalize prepositions of four or fewer letters (such as on, to, in, of, with, and for) unless the preposition is the first or last word.
  - Start with a verb to describe the action that will be performed.
  - Use a noun to describe the target of the action.
  - Avoid using "command" in the title.
