---
title: "Remote Development Tips and Tricks: Cleaning up the VS Code Server on the remote"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Remote Development Tips and Tricks: Cleaning up the VS Code Server on the remote."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting-9.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting-11.md
---

# Remote Development Tips and Tricks

> Source: https://code.visualstudio.com/docs/remote/troubleshooting.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Remote Development Tips and Tricks: Cleaning up the VS Code Server on the remote.

## Cleaning up the VS Code Server on the remote

The SSH extension provides a command for cleaning up the VS Code Server from the remote machine, Remote-SSH: Uninstall VS Code Server from Host.... The command does two things: it kills any running VS Code Server processes and it deletes the folder where the server was installed.

If you want to run these steps manually, or if the command isn't working for you, you can run a script like this:

```bash
# Kill server processes
kill -9 $(ps aux | grep vscode-server | grep $USER | grep -v grep | awk '{print $2}')
# Delete related files and folder
rm -rf $HOME/.vscode-server # Or ~/.vscode-server-insiders
```

The VS Code Server was previously installed under ~/.vscode-remote so you can check that location too.

## SSH into a remote WSL 2 host

You may want to use SSH to connect to a WSL distro running on your remote machine. Check out [this guide](https://www.hanselman.com/blog/the-easy-way-how-to-ssh-into-bash-and-wsl2-on-windows-10-from-an-external-machine) to learn how to SSH into Bash and WSL 2 on Windows 10 from an external machine.

## Filing an issue

If you are having trouble using the Remote-SSH extension and think that you need to file an issue, first make sure that you have read through the documentation on this site, and then see the [troubleshooting wiki doc](https://github.com/microsoft/vscode-remote-release/wiki/Remote-SSH-troubleshooting) for information on grabbing the log file and trying more steps that may help narrow down the source of the problem.

## Dev Containers tips

If you'd like to read about tips for using Dev Containers, you can go to Dev Containers [Tips and Tricks](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-tips-and-tricks.md).

## First time start: VS Code Server prerequisites

Some WSL Linux distributions are lacking libraries that are required by the VS Code server to start up. You can add additional libraries into your Linux distribution by using its package manager.

#### Debian and Ubuntu

Open the Debian or Ubuntu WSL shell to add wget and ca-certificates:

```sh
sudo apt-get update && sudo apt-get install wget ca-certificates
```

#### Alpine

Open the Alpine WSL shell as root (wsl -d Alpine -u root) to add libstdc++:

```sh
apk update && apk add libstdc++
```

On Windows 10 April 2018 Update (build 1803) and older, /bin/bash is required:

```sh
apk update && apk add bash
```

## Selecting the distribution used by the WSL extension

WSL: New Window will open the WSL distro registered as default.

To open a non-default distro, run code . from the WSL shell of the distro to use or use WSL: New Window using Distro.

 With WSL versions older than Windows 10, May 2019 Update (version 1903), the WSL command can only use the default distro. For this reason, the WSL extension might prompt you if you agree to change the default distro.

You can always use [wslconfig.exe](https://learn.microsoft.com/windows/wsl/wsl-config) to change your default.

For example:

```bat
wslconfig /setdefault Ubuntu
```

You can see which distributions you have installed by running:

```bat
wslconfig /l
```

## Configure the environment for the server startup

When the WSL extension starts the VS Code server in WSL, it does not run any shell configuration scripts. This was done to avoid that custom configuration scripts can prevent the startup.

If you need to configure the startup environment, you can use the environment setup script as described [here](by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl.md).
