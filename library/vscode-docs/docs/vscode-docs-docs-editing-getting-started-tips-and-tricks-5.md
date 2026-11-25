---
title: "Visual Studio Code tips and tricks: Configure the default browser"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/getting-started/tips-and-tricks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Visual Studio Code tips and tricks: Configure the default browser."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-tips-and-tricks-6.md
---

# Visual Studio Code tips and tricks

> Source: https://code.visualstudio.com/docs/editing/getting-started/tips-and-tricks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Visual Studio Code tips and tricks: Configure the default browser.

## Configure the default browser

In VS Code, you can kbstyle(Ctrl+click) (kbstyle(Cmd+click) on macOS) on a link to open it in your default browser. You can configure the default browser by setting the setting(workbench.externalBrowser) [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

Specify the full path to the browser executable as the settings value. Alternatively, to ensure correct functioning across devices, you can also use browser aliases, such as edge, chrome, or firefox.

```json
"workbench.externalBrowser": "edge"
```

## Combine multiple logs into a single view

The Output panel shows the output of various services. Each service typically has its own log. To analyze related log information from multiple services, you can combine multiple logs into a single _compound log_.

Select Create Compound Log... from the overflow menu of the Output panel.

<video src="../images/tips-and-tricks/compound-log.mp4" title="Video showing how to create a compound log that combines the log messages from two other logs." autoplay loop controls muted></video>

## Extensions

Keyboard Shortcut: kb(workbench.view.extensions)

### Find extensions

You can use multiple sources to find extensions:

* In the VS Code [Marketplace](https://marketplace.visualstudio.com/vscode).
* Search inside VS Code in the Extensions view.
* View extension recommendations
* Community curated extension lists, such as [awesome-vscode](https://github.com/viatsko/awesome-vscode).

### Find popular extensions

In the Extensions view, select the Filter control, and then either select Most Popular or Sort By > Install Count.

install extensions

### Extension recommendations

In the Extensions view, select the Filter control, and then select Recommended to view the list of recommended extensions.

show recommended extensions

### Create your own extension

Are you interested in creating your own extension? You can learn how to do this in the [Extension API documentation](https://code.visualstudio.com/api), specifically check out the [documentation on contribution points](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md).

* configuration
* commands
* keyboard shortcuts
* languages
* debuggers
* grammars
* themes
* snippets
* jsonValidation

## Simple file dialog

With the simple file dialog, you can replace the system's default file dialog for opening and saving files and folders with a simpler Quick Pick dialog within VS Code.

Setting: setting(files.simpleDialog)

Simple File Dialog

> [!TIP]
> Use the eye icon in the top right corner to show or hide files and folders starting with a dot.

When you open a folder and enter a path that doesn't exist, the simple file dialog prompts you to create the folder.

## Show Explorer view

Keyboard Shortcut: kb(workbench.view.explorer)

## Quick Open

Quickly search and open files.

Keyboard Shortcut: kb(workbench.action.quickOpen)

<video src="../images/tips-and-tricks/QuickOpen.mp4" title="Video showing Quick Open." autoplay loop controls muted></video>

Tip: Type kbstyle(?) to view command suggestions.

Quick Open command list

Typing commands such as edt or term followed by a space brings up a dropdown list.

term command in Quick Open

#### Navigate between recently opened files

Repeatedly press the Quick Open keyboard shortcut to cycle quickly between recently opened files.

#### Open multiple files from Quick Open

You can open multiple files from Quick Open by pressing kbstyle(Right Arrow). This opens the currently selected file in the background, and you can continue selecting files from Quick Open.

## Navigate between recently opened folders and workspaces

Open a recent folder or workspace.

Keyboard Shortcut: kb(workbench.action.openRecent)

Displays a Quick Pick dropdown with the list from File > Open Recent with recently opened folders and workspaces followed by files.

## Create or open a file from a link

Keyboard Shortcut: kbstyle(Ctrl+click) (kbstyle(Cmd+click) on macOS)

You can quickly open a file or image, or create a new file by moving the cursor to the file link and then pressing kbstyle(Ctrl+click).

<video src="../images/tips-and-tricks/create_open_file.mp4" title="Video showing create and open file." autoplay loop controls muted></video>
