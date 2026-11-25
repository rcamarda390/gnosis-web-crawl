---
title: "Julia in Visual Studio Code: Julia view"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/julia.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Julia in Visual Studio Code: Julia view."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-julia.md
---

# Julia in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/julia.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Julia in Visual Studio Code: Julia view.

## Julia view

By default, on the left side of the window in the Activity bar, you will see the Julia three dots logo as shown below:

Julia icon in the Activity bar

If you select the Julia icon, the Julia view will open that displays sections for Workspace, Documentation, and the Plot Navigator. The Workspace section displays a collection of source code that is loaded into your active Julia session. By default, it will be blank since you have not yet run any code, but after you run something, you will be able to see the state of the workspace.

Julia Workspace

The Documentation section lets you review details about specific Julia functions without needing to open a separate browser window. You can search the documentation of any Julia package you have loaded into your active session (by doing using some_package), but by default, the search bar will only display results from the core Julia documentation.

Julia Documentation

There is also a built-in Plot Navigator, which can be very helpful when you are working on projects with visualization components. You can set the plots to render by default in VS Code and then conveniently navigate back and forth through them.

## Next steps

This has been a brief overview showing the Julia extension features within VS Code. For more information, see the details provided in the Julia extension [README](https://github.com/julia-vscode/julia-vscode#julia).

To stay up to date on the latest features/bug fixes for the Julia extension, see the [CHANGELOG](https://github.com/julia-vscode/julia-vscode/blob/master/CHANGELOG.md).

If you have any issues or feature requests, feel free to log them in the Julia extension [GitHub repo](https://github.com/julia-vscode/julia-vscode/issues).

If you'd like to learn more about VS Code, try these topics:

* [Basic Editing](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) - A quick introduction to the basics of the VS Code editor.
* [Install an Extension](by-subject/vscode-docs/docs/vscode-docs-docs-configure-extensions-extension-marketplace.md) - Learn about other extensions are available in the [Marketplace](https://marketplace.visualstudio.com/vscode).
* [Code Navigation](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md) - Move quickly through your source code.
