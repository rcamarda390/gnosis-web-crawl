---
title: "Remote Development using SSH: Connect to a remote host"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/ssh.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Remote Development using SSH: Connect to a remote host."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh-3.md
---

# Remote Development using SSH

> Source: https://code.visualstudio.com/docs/remote/ssh.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Remote Development using SSH: Connect to a remote host.

## Connect to a remote host

To connect to a remote host for the first time, follow these steps:

1. Verify you can connect to the SSH host by running the following command from a terminal / PowerShell window replacing user@hostname as appropriate.

    ```bash
    ssh user@hostname
    # Or for Windows when using a domain / AAD account
    ssh user@domain@hostname
    ```

2. In VS Code, select Remote-SSH: Connect to Host... from the Command Palette (kbstyle(F1), kb(workbench.action.showCommands)) and use the same user@hostname as in step 1.

Illustration of user@host input box

3. If VS Code cannot automatically detect the type of server you are connecting to, you will be asked to select the type manually.

Illustration of platform selection

    Once you select a platform, it will be stored in [VS Code settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) under the remote.SSH.remotePlatform property so you can change it at any time.

4. After a moment, VS Code will connect to the SSH server and set itself up. VS Code will keep you up-to-date using a progress notification and you can see a detailed log in the Remote - SSH output channel.

    > Tip: Connection hanging or failing? See [troubleshooting tips](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) for information on resolving common problems.
    >
    > If you see errors about SSH file permissions, see the section on [Fixing SSH file permission errors](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md).

5. After you are connected, you'll be in an empty window. You can always refer to the Status bar to see which host you are connected to.

SSH Status bar item

    Clicking on the Status bar item will provide a list of remote commands while you are connected.

6. You can then open any folder or workspace on the remote machine using File > Open... or File > Open Workspace... just as you would locally!

File Open on a remote SSH host

## Connect to a remote host (cont. 1)

From here, install any extensions you want to use when connected to the host and start editing!

> Note: On ARMv7l / ARMv8l glibc SSH hosts, some extensions may not work due to x86 compiled native code inside the extension.

## Open a folder on a remote SSH host in a container

If you are using a Linux or macOS SSH host, you can use the Remote - SSH and [Dev Containers](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md) extensions together to open a folder on your remote host inside of a container. You do not even need to have a Docker client installed locally.

To do so:

1. Follow the [installation](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md) steps for installing Docker on your remote host and VS Code and the Dev Containers extension locally.
1. Optional: Set up SSH [key based authentication](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) to the server so you do not need to enter your password multiple times.
1. Follow the quick start for the Remote - SSH extension to connect to a host and open a folder there.
1. Use the Dev Containers: Reopen in Container command from the Command Palette (kbstyle(F1), kb(workbench.action.showCommands)).

The rest of the [Dev Containers quick start](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md) applies as-is. You can learn more about the [Dev Containers extension in its documentation](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md). You can also see the [Develop on a remote Docker host](https://code.visualstudio.com/remote/advancedcontainers/develop-remote-host.md) article for other options if this model does not meet your needs.

## Disconnect from a remote host

To close the connection when you finish editing files on the remote host, choose File > Close Remote Connection to disconnect from the host. The default configuration does not include a keyboard shortcut for this command. You can also simply exit VS Code to close the remote connection.
