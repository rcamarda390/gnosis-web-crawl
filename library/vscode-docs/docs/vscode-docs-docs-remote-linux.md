---
title: "Remote Development with Linux"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/linux.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Remote Development with Linux."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-linux-2.md
---

# Remote Development with Linux

> Source: https://code.visualstudio.com/docs/remote/linux.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Remote Development with Linux.

Linux is a highly variable environment and the large number of server, container, and desktop distributions can make it difficult to know what is supported. Visual Studio Code Remote Development has prerequisites for the specific host / container / WSL distribution you will be connecting to.

The extensions are known to work when connecting to recent stable/LTS version of:

* Ubuntu 64-bit x86, ARMv8l (AArch64) (20.04+)
* Debian 64-bit x86, ARMv8l (AArch64) (Buster/10+)
* Raspberry Pi OS ARMv7l (AArch32) 32-bit (Buster/10+) (previously called Raspbian)
* CentOS / RHEL 64-bit x86 (8+)
* Alpine Linux 64-bit x86 containers or WSL hosts (3.16+) in Dev Containers, WSL

The following non-Linux SSH hosts are also supported:

* Windows 10/11 / Server 2016/2019 SSH hosts (1803+) using the [official OpenSSH Server](https://learn.microsoft.com/windows-server/administration/openssh/openssh_install_firstuse).
* macOS 10.14+ (Mojave) SSH hosts with [Remote Login enabled](https://support.apple.com/guide/mac-help/allow-a-remote-computer-to-access-your-mac-mchlp1066/mac).

However, if you are using a non-standard configuration or downstream distribution of Linux, you may run into issues. This document provides information on requirements as well as tips to help you get up and running even if your configuration is only community-supported.

Note that other extensions may have dependencies beyond those listed here. Some extensions also contain compiled native code that may not work on Alpine Linux, or ARMv7 (AArch32), or ARMv8 (AArch64). These platforms are considered in "preview" for this reason. If you encounter an issue that only occurs with a particular extension, contact the extension authors for information on their native dependencies.

## Local Linux prerequisites

If you are running Linux locally, the [VS Code prerequisites](https://code.visualstudio.com/docs/supporting/requirements.md) drive most of the requirements.

In addition, specific Remote Development extensions have further requirements:

* Remote - SSH: ssh needs to be in the path. The shell binary is typically in the openssh-client package.
* Dev Containers: Docker CE/EE 18.06+ and Docker Compose 1.21+. Follow the [official install instructions for Docker CE/EE for your distribution](https://docs.docker.com/install/#supported-platforms). If you are using Docker Compose, follow the [Install Docker Compose directions](https://docs.docker.com/compose/install/) as well. (Note that the Ubuntu Snap package is not supported and packages in distributions may be out of date.) docker and docker-compose must also be in the path. However, Docker does not need to be running if you are [using a remote host](https://aka.ms/vscode-remote/containers/remote-host). You can learn more about ways to configure Docker in the [Dev Containers documentation](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md).
