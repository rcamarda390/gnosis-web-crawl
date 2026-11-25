---
title: "Developing in WSL: Debugging in WSL"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/wsl.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Developing in WSL: Debugging in WSL."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl-4.md
---

# Developing in WSL

> Source: https://code.visualstudio.com/docs/remote/wsl.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Developing in WSL: Debugging in WSL.

## Debugging in WSL

Once you've opened a folder in WSL, you can use VS Code's debugger in the same way you would when running the application locally. For example, if you select a launch configuration in launch.json and start debugging (kb(workbench.action.debug.start)), the application will start on remote host and attach the debugger to it.

See the [debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) documentation for details on configuring VS Code's debugging features in .vscode/launch.json.

## WSL specific settings

VS Code's local user settings are also reused when you have opened a folder in WSL. While this keeps your user experience consistent, you may want to vary some of these settings between your local machine and WSL. Fortunately, once you have connected to WSL, you can also set WSL specific settings by running the Preferences: Open Remote Settings command from the Command Palette (kbstyle(F1)) or by selecting the Remote tab in the Settings editor. These will override any local settings you have in place whenever you open a folder in WSL.

## Advanced: Environment setup script

When VS Code Remote is started in WSL, no shell startup scripts are run. This was done to avoid issues with startup scripts that are tuned for shells. If you want to run additional commands or modify the environment this can be done in a setup script ~/.vscode-server/server-env-setup (Insiders: ~/.vscode-server-insiders/server-env-setup). If present, the script is processed before the server is started.

The script needs to be a valid Bourne shell script. Be aware that an invalid script will prevent the server from starting up. If you end up with a script that prevents the server from starting, you will have to use a regular WSL shell and delete or rename the setup script.

Check the WSL log (WSL: Show Log) for output and errors.

## Advanced: Opening a WSL 2 folder in a container

If you are using WSL 2 and [Docker Desktop's WSL 2 back-end](https://docs.docker.com/docker-for-windows/wsl-tech-preview/), you can use the [Dev Containers](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md) extension to work with source code stored inside WSL! Just follow these steps:

1. If you have not already, [install and setup](https://docs.docker.com/docker-for-windows/wsl-tech-preview/) Docker Desktop's WSL 2 support.

    > Tip:  Go to Settings > Resources > WSL Integration and enable Docker integration with the WSL distribution you will be using.

2. If you have not already, install the [Dev Containers](https://aka.ms/vscode-remote/download/containers) extension along with the WSL extension.

3. Next, open your source code folder in WSL as you would normally.

4. Once your folder is open in WSL, select Dev Containers: Reopen in Container from the Command Palette (kbstyle(F1)).

5. If the folder does not have a .devcontainer/devcontainer.json file in it, you'll be asked to pick a starting point from a filterable list or an existing [Dockerfile](https://docs.docker.com/engine/reference/builder/) or [Docker Compose file](https://docs.docker.com/compose/compose-file/#compose-file-structure-and-examples) (if one exists).

Select a node dev container definition

6. The VS Code window (instance) will reload and start building the dev container. A progress notification provides status updates.

Dev Container Progress Notification

7. After the build completes, VS Code will automatically connect to the container. You can now work with your source code from inside the container.

See the [Dev Containers documentation](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md) for more information.

## Known limitations

This section contains a list of common issues with WSL. The intent is not to provide a complete list of issues but to highlight some of the common problems seen with WSL.

See [here for a list of active issues](https://aka.ms/vscode-remote/wsl/issues) related to WSL.
