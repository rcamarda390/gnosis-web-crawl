---
title: "Supporting Remote Development and GitHub Codespaces: Debugging with GitHub Codespaces"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/advanced-topics/remote-extensions.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Supporting Remote Development and GitHub Codespaces: Debugging with GitHub Codespaces."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions.md
  - by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions-2.md
  - by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions-4.md
---

# Supporting Remote Development and GitHub Codespaces

> Source: https://code.visualstudio.com/api/advanced-topics/remote-extensions.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Supporting Remote Development and GitHub Codespaces: Debugging with GitHub Codespaces.

## Debugging with GitHub Codespaces

Debugging your extension in [GitHub Codespaces](https://docs.github.com/github/developing-online-with-codespaces) preview can be a great starting point since you can use both VS Code and the Codespaces browser-based editor for testing and troubleshooting. You can also use a custom development container if preferred.

Follow these steps:

1. Navigate to the repository that contains your extension on GitHub and [open it in a codespace](https://docs.github.com/github/developing-online-with-codespaces/creating-a-codespace) to work with it in a browser-based editor. You can also [open the codespace in VS Code](https://docs.github.com/github/developing-online-with-codespaces/using-codespaces-in-visual-studio-code) if you prefer.

2. While the default image for GitHub Codespaces should have all the needed prerequisites for most extensions, you can install any other required dependencies (for example, using yarn install or sudo apt-get) in a new VS Code terminal window (kb(workbench.action.terminal.new)).

3. Finally, press kb(workbench.action.debug.start) or use the Run and Debug view to launch the extension inside in the codespace.

    > Note: You will not be able to open the extension source code folder in the window that appears, but you can open a sub-folder or somewhere else in the codespace.

The extension development host window that appears will include your extension running in a codespace with the debugger attached to it.

## Debugging in a custom development container

Follow these steps:

1. To use a development container locally, [install and configure the Dev Containers extension](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md), and use File > Open... / Open Folder... to open your source code locally in VS Code. To use Codespaces instead, navigate to the repository that contains your extension on GitHub and [open it in a codespace](https://docs.github.com/github/developing-online-with-codespaces/creating-a-codespace) to work with it in a browser-based editor. You can also [open the codespace in VS Code](https://docs.github.com/github/developing-online-with-codespaces/using-codespaces-in-visual-studio-code) if you prefer.

2. Select Dev Containers: Add Dev Container Configuration Files... or Codespaces: Add Dev Container Configuration Files... from the Command Palette (kbstyle(F1)), and pick Node.js & TypeScript (or Node.js if you are not using TypeScript) to add the needed container configuration files.

3. Optional: After this command runs, you can modify the contents of the .devcontainer folder to include additional build or runtime requirements. See the in-depth [Create a Dev Container](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-create-dev-container.md) documentation for details.

4. Run Dev Containers: Reopen in Container or Codespaces: Add Dev Container Configuration Files... and in a moment, VS Code will set up the container and connect. You will now be able to develop your source code from inside the container just as you would in the local case.

5. Run yarn install or npm install in a new VS Code terminal window (kb(workbench.action.terminal.new)) to ensure the Linux versions Node.js native dependencies are installed. You can also install other OS or runtime dependencies, but you may want to add these to .devcontainer/Dockerfile as well so they are available if you rebuild the container.

6. Finally, press kb(workbench.action.debug.start) or use the Run and Debug view to launch the extension inside this same container and attach the debugger.

## Debugging in a custom development container (cont. 1)

    > Note: You will not be able to open the extension source code folder in the window that appears, but you can open a sub-folder or somewhere else in the container.

The extension development host window that appears will include your extension running in the container you defined in step 2 with the debugger attached to it.
