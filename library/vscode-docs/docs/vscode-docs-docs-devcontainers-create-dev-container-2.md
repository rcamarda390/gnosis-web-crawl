---
title: "Create a Dev Container: Create a devcontainer.json file (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/devcontainers/create-dev-container.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Create a Dev Container: Create a devcontainer.json file (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-create-dev-container.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-create-dev-container-3.md
---

# Create a Dev Container

> Source: https://code.visualstudio.com/docs/devcontainers/create-dev-container.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Create a Dev Container: Create a devcontainer.json file (cont. 1).

## Create a devcontainer.json file (cont. 1)

> Note: Additional configuration will already be added to the container based on what's in the base image. For example, we add the streetsidesoftware.code-spell-checker extension above, and the container will also include "dbaeumer.vscode-eslint" as [that's part of mcr.microsoft.com/devcontainers/typescript-node](https://github.com/devcontainers/images/blob/main/src/javascript-node/.devcontainer/devcontainer.json#L27). This happens automatically when pre-building using devcontainer.json, which you may read more about in the [pre-build section](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md).

With the above devcontainer.json, your dev container is functional, and you can connect to and start developing within it. Try it out with the Dev Containers: Reopen in Container command:

Quick pick with list of Dev Containers commands

After running this command, when VS Code restarts, you're now within a Node.js and TypeScript dev container with port 3000 forwarded and the ESLint extension installed. Once you're connected, notice the green remote indicator on the left of the Status bar to show you are connected to your dev container:

VS Code instance connected to dev container

## Additional dev container scenarios

Through a devcontainer.json file, you can:

* Spin up a stand-alone container to isolate your toolchain or speed up setup.
* Work with a container deployed application defined by an image, Dockerfile, or Docker Compose.
* [Use Docker or Kubernetes](https://code.visualstudio.com/remote/advancedcontainers/use-docker-kubernetes.md) from inside a dev container to build and deploy your app.

If devcontainer.json's supported workflows do not meet your needs, you can also [attach to an already running container instead](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-attach-container.md).

> Tip: Want to use a remote Docker host? See the [Develop on a remote Docker host](https://code.visualstudio.com/remote/advancedcontainers/develop-remote-host.md) article for details on setup.

## Install additional software

You may want to install additional software in your dev container. Once VS Code is connected to the container, you can open a VS Code terminal and execute any command against the OS inside the container. This allows you to install new command-line utilities and spin up databases or application services from inside the Linux container.

Most container images are based on Debian or Ubuntu, where the apt or apt-get command is used to install new packages. You can learn more about the command [in Ubuntu's documentation](https://help.ubuntu.com/lts/serverguide/apt.html). Alpine images include a [similar apk command](https://wiki.alpinelinux.org/wiki/Alpine_Linux_package_management) while CentOS / RHEL / Oracle SE / Fedora images [use yum](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/6/html/deployment_guide/ch-yum) or [more recently dnf](https://fedoraproject.org/wiki/DNF?rd=Dnf).

Documentation for the software you want to install will usually provide specific instructions, but you may not need to prefix commands with sudo if you are running as root in the container.

For example:

```bash
# If running as root
apt-get update
apt-get install <package>
```

If you are running as root, you can install software as long as sudo is configured in your container. All predefined containers have sudo set up, but the [Add a non-root user to a container](https://code.visualstudio.com/remote/advancedcontainers/add-nonroot-user.md) article can help you set this up for your own containers. Regardless, if you install and configure sudo, you'll be able to use it when running as any user including root.

```bash
# If sudo is installed and configured
sudo apt-get update
sudo apt-get install <package>
```

Let's say you want to install Git. You could run the following commands in the integrated terminal in VS Code:

```bash
# If sudo is installed and configured
sudo apt-get update
# Install Git
sudo apt-get install git
```
