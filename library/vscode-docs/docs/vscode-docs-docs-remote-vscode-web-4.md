---
title: "Visual Studio Code for the Web: Continue working in a different environment"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/vscode-web.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Visual Studio Code for the Web: Continue working in a different environment."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-vscode-web.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-vscode-web-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-vscode-web-5.md
---

# Visual Studio Code for the Web

> Source: https://code.visualstudio.com/docs/remote/vscode-web.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Visual Studio Code for the Web: Continue working in a different environment.

## Continue working in a different environment

In some cases, you will want to access a different environment that has the ability to run code. You can switch to working on a repository in a development environment that has support for a local file system and full language and development tooling.

The GitHub Repositories extension makes it easy for you to clone the repository locally, reopen it on the desktop, or create a GitHub codespace for the current repository (if you have the [GitHub Codespaces](https://marketplace.visualstudio.com/items?itemName=GitHub.codespaces) extension installed and access to create GitHub codespaces). To do this, use the Continue Working On... command available from the Command Palette (kbstyle(F1)) or click on the Remote indicator in the Status bar.

## Saving and sharing work

When working on a local file in the web, your work is saved automatically if you have [Auto Save](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) enabled. You can also save manually as you do when working in desktop VS Code (for example File > Save).

When working on a remote repository, your work is saved in the browser's local storage until you commit it. If you open a repo or pull request using GitHub Repositories, you can push your changes in the Source Control view to persist any new work.

You can also continue working in other environments via Continue Working On.

The first time that you use Continue Working On with uncommitted changes, you will have the option to bring your edits to your selected development environment using Cloud Changes, which uses a VS Code service to store your pending changes. This is described further in the [GitHub Repositories](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-github.md) doc.

## Use your own compute instance with Remote Tunnels

You may develop against another machine in VS Code for the Web using the [Remote - Tunnels](https://marketplace.visualstudio.com/items?itemName=ms-vscode.remote-server) extension.

The Remote - Tunnels extension lets you connect to a remote machine, like a desktop PC or virtual machine (VM), via a secure tunnel. You can then securely connect to that machine from anywhere, without the requirement of SSH. This lets you "bring your own compute" to vscode.dev, enabling additional scenarios like running your code in the browser.

You may learn more about Remote - Tunnels in its [documentation](by-subject/vscode-docs/docs/vscode-docs-docs-remote-tunnels.md).

## Safe exploration

VS Code for the Web runs entirely in your web browser's sandbox and offers a very limited execution environment.

When accessing code from remote repositories, the web editor doesn't "clone" the repo, but instead loads the code by invoking the services' APIs directly from your browser; this further reduces the attack surface when cloning untrusted repositories.

When working with local files, VS Code for the Web loads them through your browser's file system access APIs, which limit the scope of what the browser can access.

## Run anywhere

Similar to [GitHub Codespaces](by-subject/vscode-docs/docs/vscode-docs-docs-remote-codespaces.md), VS Code for the Web can run on tablets, like iPads.
