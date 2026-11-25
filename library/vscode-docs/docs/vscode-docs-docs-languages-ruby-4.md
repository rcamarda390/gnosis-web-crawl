---
title: "Ruby in Visual Studio Code: Debugging through launch tasks"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/ruby.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Ruby in Visual Studio Code: Debugging through launch tasks."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-ruby.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-ruby-3.md
---

# Ruby in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/ruby.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Ruby in Visual Studio Code: Debugging through launch tasks.

## Debugging through launch tasks

To use the debugger through launch tasks, you will need to create [debugging configurations](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging-configuration.md)
in a launch.json file. The configuration lets you configure the program to be executed.

To create a launch.json for a Ruby program:

1. In the Debug view (kb(workbench.view.debug)), select the create a launch.json file link.
2. This displays a dropdown with several default launch configuration types. You can pick the first option, but we'll add more configurations.
3. We can now edit the created .vscode/launch.json file to add more ways to launch your Ruby program for debugging.

Example:

```json
{
    "version": "0.2.0",
    "configurations": [
        // Launch the debugger for any given program. In this case, it will run the current file using Ruby
        {
            "type": "ruby_lsp",
            "name": "Debug",
            "request": "launch",
            "program": "ruby ${file}",
        },
        // Launch the debugger for the current test file
        {
            "type": "ruby_lsp",
            "request": "launch",
            "name": "Debug test file",
            "program": "ruby -Itest ${relativeFile}"
        },
        // Attach the debugger client to an existing Ruby process that has already been launched with the debugger
        // server
        {
            "type": "ruby_lsp",
            "request": "attach",
            "name": "Attach to existing server",
        }
    ]
}
```

After adding the launch configurations, we can debug Ruby programs by adding breakpoints and executing our launch tasks.

1. Open a Ruby file and click the left gutter in the editor to set a break point. It should display as a red dot.

Red breakpoint dot in the left gutter of the editor

2. Start debugging by selecting the desired task under Run and Debug and clicking the start debugging button (default keyboard shortcut kb(workbench.action.debug.start)).

Debug session stopped at breakpoint

## Next steps

This has been a brief overview showing the Ruby LSP extension features within VS Code. For more information, see the details provided in the Ruby LSP [documentation](https://shopify.github.io/ruby-lsp), including how to tune specific [VS Code editor](https://github.com/Shopify/ruby-lsp/blob/main/vscode/README.md) configurations.

To stay up to date on the latest features/bug fixes for the Ruby LSP extension, see the Releases page for the [monorepo](https://github.com/Shopify/ruby-lsp/releases), which includes both the server and VS Code extension implementations.

If you have any issues or feature requests, feel free to log them in the Ruby LSP's [GitHub repo](https://github.com/Shopify/ruby-lsp/issues).

If you'd like to learn more about VS Code, try these topics:

* [Basic Editing](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) - A quick introduction to the basics of the VS Code editor.
* [Install an Extension](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md) - Learn about other extensions are available in the [Marketplace](https://marketplace.visualstudio.com/vscode).
* [Code Navigation](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md) - Move quickly through your source code.
