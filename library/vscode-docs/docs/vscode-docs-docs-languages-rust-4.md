---
title: "Rust in Visual Studio Code: Formatting"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/rust.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Rust in Visual Studio Code: Formatting."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-rust.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-rust-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-rust-5.md
---

# Rust in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/rust.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Rust in Visual Studio Code: Formatting.

## Formatting

The Rust toolset includes a formatter, [rustfmt](https://github.com/rust-lang/rustfmt), which can format your source code to conform to Rust conventions. You can format your Rust file using kb(editor.action.formatDocument) or by running the Format Document command from the Command Palette or the context menu in the editor.

You also have the option to run the formatter on each save (Editor: Format On Save) or paste (Format On Paste) to keep your Rust code properly formatted automatically while you are working.

## Debugging

The rust-analyzer extension supports debugging Rust from within VS Code.

### Install debugging support

To start debugging, you will first need to install one of two language extension with debugging support:

* [Microsoft C++](https://marketplace.visualstudio.com/items?itemName=ms-vscode.cpptools) (ms-vscode.cpptools) – *on Windows*
* [CodeLLDB](https://marketplace.visualstudio.com/items?itemName=vadimcn.vscode-lldb) (vadimcn.vscode-lldb) – *on macOS/Linux*

If you forget to install one of these extensions, rust-analyzer will provide a notification with links to the Visual Studio Marketplace when you try to start a debug session.

rust-analyzer notification to install a debugging extension

### Using Rust Analyzer: Debug

The rust-analyzer extension has basic debugging support via the Rust Analyzer: Debug command available in the Command Palette (kb(workbench.action.showCommands)) and the Run|Debug CodeLens in the editor.

Let's debug the Hello World program, we created earlier. First we will set a breakpoint in main.rs.

1. You'll need to enable the setting Debug: Allow Breakpoints Everywhere, which you can find in the Settings editor (kb(workbench.action.openSettings)) by searching on 'everywhere`.

Debug: Allow Breakpoints Everywhere in the Settings editor

2. Open main.rs and click the left gutter in the editor to set a break point on the println! line. It should display as a red dot.

Red breakpoint dot in the left gutter of the editor

3. To start debugging, use either the Rust Analyzer: Debug command or select the Debug CodeLens about main().

Debug session stopped at breakpoint

## Next steps

This has been a brief overview showing the rust-analyzer extension features within VS Code. For more information, see the details provided in the Rust Analyzer extension [User Manual](https://rust-analyzer.github.io/manual.html), including how to tune specific [VS Code editor](https://rust-analyzer.github.io/manual.html#vs-code-2) configurations.

To stay up to date on the latest features/bug fixes for the rust-analyzer extension, see the [CHANGELOG](https://rust-analyzer.github.io/thisweek). You can also try out new features and fixes by installing the rust-analyzer Pre-Release Version available in the Extensions view Install dropdown.

If you have any issues or feature requests, feel free to log them in the rust-analyzer extension [GitHub repo](https://github.com/rust-lang/rust-analyzer/issues).

If you'd like to learn more about VS Code, try these topics:

* [Basic Editing](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) - A quick introduction to the basics of the VS Code editor.
* [Install an Extension](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md) - Learn about other extensions are available in the [Marketplace](https://marketplace.visualstudio.com/vscode).
* [Code Navigation](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md) - Move quickly through your source code.
