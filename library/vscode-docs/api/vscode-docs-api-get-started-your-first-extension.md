---
title: "Your First Extension"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/get-started/your-first-extension.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Your First Extension."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-get-started-your-first-extension-2.md
---

# Your First Extension

> Source: https://code.visualstudio.com/api/get-started/your-first-extension.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Your First Extension.

In this topic, we'll teach you the fundamental concepts for building extensions. Make sure you have [Node.js](https://nodejs.org) and [Git](https://git-scm.com/) installed.

First, use [Yeoman](https://yeoman.io/) and [VS Code Extension Generator](https://www.npmjs.com/package/generator-code) to scaffold a TypeScript or JavaScript project ready for development.

- If you do not want to install Yeoman for later use, run the following command:

  ```bash
  npx --package yo --package generator-code -- yo code
  ```

- If you instead want to install Yeoman globally to ease running it repeatedly, run the following command:

  ```bash
  npm install --global yo generator-code

  yo code
  ```

For a TypeScript project, fill out the following fields:

```bash
# ? What type of extension do you want to create? New Extension (TypeScript)
# ? What's the name of your extension? HelloWorld
### Press <Enter> to choose default for all options below ###

# ? What's the identifier of your extension? helloworld
# ? What's the description of your extension? LEAVE BLANK
# ? Initialize a git repository? Y
# ? Which bundler to use? unbundled
# ? Which package manager to use? npm

# ? Do you want to open the new folder with Visual Studio Code? Open with `code`

```

Inside the editor, open src/extension.ts and press kb(workbench.action.debug.start) or run the command Debug: Start Debugging from the Command Palette (kb(workbench.action.showCommands)). This will compile and run the extension in a new Extension Development Host window.

> Tip: When you launch the Extension Development Host from VS Code, it can reuse an existing profile with your settings and extensions. You can add "--profile-temp" to the args array in .vscode/launch.json to launch it with a new, empty temporary profile.

Run the Hello World command from the Command Palette (kb(workbench.action.showCommands)) in the new window:

## Your First Extension (continued 1)

<video loop muted playsinline controls title="Launch your first VS Code extension video">
  <source src="/assets/api/get-started/your-first-extension/launch.mp4" type="video/mp4">
</video>

You should see the Hello World from HelloWorld! notification showing up. Success!

If you aren't able to see the Hello World command in the debug window, check the package.json file and make sure that engines.vscode version is compatible with the installed version of VS Code.

## Developing the extension

Let's make a change to the message:

1. Change the message from "Hello World from HelloWorld!" to "Hello VS Code" in extension.ts.
1. Run Developer: Reload Window in the new window.
1. Run the command Hello World again.

You should see the updated message showing up.

<video loop muted playsinline controls title="Reload VS Code extension video">
  <source src="/assets/api/get-started/your-first-extension/reload.mp4" type="video/mp4">
</video>

Here are some ideas for things for you to try:

- Give the Hello World command a new name in the Command Palette.
- [Contribute](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) another command that displays current time in an information message. Contribution points are static declarations you make in the package.json [Extension Manifest](by-subject/vscode-docs/api/vscode-docs-api-references-extension-manifest.md) to extend VS Code, such as adding commands, menus, or keybindings to your extension.
- Replace the vscode.window.showInformationMessage with another [VS Code API](by-subject/vscode-docs/api/vscode-docs-api-references-vscode-api.md) call to show a warning message.

## Debugging the extension

VS Code's built-in debugging functionality makes it easy to debug extensions. Set a breakpoint by clicking the gutter next to a line, and VS Code will hit the breakpoint. You can hover over variables in the editor or use the Run and Debug view in the left to check a variable's value. The Debug Console allows you to evaluate expressions.

<video loop muted playsinline controls title="Debug VS Code extension video">
  <source src="/assets/api/get-started/your-first-extension/debug.mp4" type="video/mp4">
</video>

You can learn more about debugging Node.js apps in VS Code in the [Node.js Debugging Topic](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md).
