---
title: "Visual Studio Code tips and tricks: Customization"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/getting-started/tips-and-tricks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Visual Studio Code tips and tricks: Customization."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks-4.md
---

# Visual Studio Code tips and tricks

> Source: https://code.visualstudio.com/docs/editing/getting-started/tips-and-tricks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Visual Studio Code tips and tricks: Customization.

## Customization

There are many options to customize VS Code to meet your preferences:

* Change your theme
* Change your keyboard shortcuts
* Tune your settings
* Add JSON validation
* Create snippets
* Install extensions

## Change your theme

VS Code comes with a number of built-in [color themes](by-subject/vscode-docs/docs/vscode-docs-docs-configure-themes.md). Use the Preferences: Color Theme command or use the keyboard shortcut.

Keyboard Shortcut: kb(workbench.action.selectTheme)

<video src="../images/tips-and-tricks/PreviewThemes.mp4" title="Video showing Preview themes." autoplay loop controls muted></video>

You can install more themes from the VS Code extension [Marketplace](https://marketplace.visualstudio.com/search?target=VSCode&category=Themes&sortBy=Installs). Select the Preferences: Color Theme > + Browse Additional Color Themes... command to search themes from the Marketplace.

Additionally, you can install and change your File Icon themes.

<video src="../images/tips-and-tricks/PreviewFileIconThemes.mp4" title="Video showing File icon themes." autoplay loop controls muted></video>

## Keymaps

Are you used to keyboard shortcuts from another editor? You can install a Keymap extension that brings the keyboard shortcuts from your favorite editor to VS Code. Use the Preferences: Keymaps command to see the current list on the [Visual Studio Marketplace](https://marketplace.visualstudio.com/search?target=VSCode&category=Keymaps&sortBy=Installs).

Some of the more popular keymaps are:

* [Vim](https://marketplace.visualstudio.com/items?itemName=vscodevim.vim)
* [Sublime Text Keymap](https://marketplace.visualstudio.com/items?itemName=ms-vscode.sublime-keybindings)
* [Emacs Keymap](https://marketplace.visualstudio.com/items?itemName=hiro-sun.vscode-emacs)
* [Atom Keymap](https://marketplace.visualstudio.com/items?itemName=ms-vscode.atom-keybindings)
* [Brackets Keymap](https://marketplace.visualstudio.com/items?itemName=ms-vscode.brackets-keybindings)
* [Eclipse Keymap](https://marketplace.visualstudio.com/items?itemName=alphabotsec.vscode-eclipse-keybindings)
* [Visual Studio Keymap](https://marketplace.visualstudio.com/items?itemName=ms-vscode.vs-keybindings)

## Customize your keyboard shortcuts

You can view and customize the keyboard shortcuts in the Keyboard Shortcuts editor. Use the Preferences: Open Keyboard Shortcuts command or use the shortcut to open the editor.

Keyboard Shortcut: kb(workbench.action.openGlobalKeybindings)

Select the pencil icon or use kbstyle(Enter) on a specific entry to edit the keyboard shortcut. Filter the list by using the search field.

keyboard shortcuts

You can also search for shortcuts and add your own keyboard shortcuts to the keybindings.json file.

<video src="../images/tips-and-tricks/KeyboardShortcuts.mp4" title="Video showing customize keyboard shortcuts." autoplay loop controls muted></video>

See more in [Key Bindings for Visual Studio Code](by-subject/vscode-docs/docs/vscode-docs-docs-configure-keybindings.md).
