---
title: "Tutorial: Get started with Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/editing/getting-started/editor-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Tutorial: Get started with Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-editor-tutorial-2.md
---

# Tutorial: Get started with Visual Studio Code

> Source: https://code.visualstudio.com/docs/editing/getting-started/editor-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tutorial: Get started with Visual Studio Code.

In this tutorial, you create a small recipe app while learning the key features of Visual Studio Code. You work with files and the user interface, preview and debug the app, customize settings, explore optional extensions, and save your work with Git. The tutorial uses plain HTML, CSS, and JavaScript, with no additional extensions, build tools, runtime, AI account, or coding assistant required.

> [!TIP]
> If you prefer a video introduction to Visual Studio Code, watch the [Getting Started video](https://www.youtube.com/watch?v=f8_uF_IDV50) on our YouTube channel.

<div class="docs-action" data-show-in-doc="false" data-show-in-sidebar="true" title="Watch the introduction video">
Learn about the key features of Visual Studio Code in our introduction video.

* [Watch video](https://www.youtube.com/watch?v=f8_uF_IDV50)

</div>

## Prerequisites

* [Download and install Visual Studio Code on your computer](https://code.visualstudio.com/download).
* For the source control exercise, complete the [Git prerequisites](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-quickstart.md). These prerequisites include installing Git and configuring your Git author name and email address. You can complete the earlier sections without Git.

## Open a folder in VS Code

You can use VS Code to work on individual files for quick edits, or you can open a folder as a *workspace*. Start with a new folder so that the tutorial files and Git history are separate from your other projects.

1. Create an empty folder named vscode101 outside any existing Git repository.

1. Open Visual Studio Code, and then select File > Open Folder....

1. Select the vscode101 folder, and then select Select Folder (Open on macOS).

    VS Code now considers the folder a workspace.

1. On the Workspace Trust dialog, select Yes, I trust the authors.

Screenshot showing the Workspace Trust dialog.

    > [!IMPORTANT]
    > Workspace Trust lets you decide whether code in your project folder can run in VS Code. When you download code from the internet, review it before you trust the folder. Learn more about [Workspace Trust](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md).

1. Confirm that the Explorer view shows the vscode101 folder.

    You use the Explorer view to view and manage the files and folders in your workspace.

Screenshot showing the Explorer view with the vscode101 folder open.

> [!TIP]
> When you open a folder, VS Code can restore its open files, active view, and editor layout. You can also configure settings and debug configurations for only that folder. Learn more about [workspaces](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspaces.md).

## Explore the user interface

Take a quick tour of the user interface before you create the app.

## Switch between views with the Activity Bar

1. Use the Activity Bar to switch between views.

Screenshot showing the Activity Bar.

    > [!TIP]
    > Hover over an Activity Bar item to see its name and keyboard shortcut. Select the item again to close the view.

1. Notice that the Primary Side Bar changes to show information for the selected view.

    For example, the Run and Debug view contains controls for configuring and starting a debugging session.

Screenshot showing the Activity Bar and the Run and Debug view in the Primary Side Bar.
