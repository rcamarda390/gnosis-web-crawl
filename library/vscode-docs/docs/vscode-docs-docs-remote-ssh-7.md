---
title: "Remote Development using SSH: What are the connectivity requirements for the VS Code Server when it is running on a remo"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/ssh.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Remote Development using SSH: What are the connectivity requirements for the VS Code Server when it is running on a remo."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh-6.md
---

# Remote Development using SSH

> Source: https://code.visualstudio.com/docs/remote/ssh.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Remote Development using SSH: What are the connectivity requirements for the VS Code Server when it is running on a remo.

## What are the connectivity requirements for the VS Code Server when it is running on a remote machine / VM?

Installation of VS Code Server requires that your local machine has outbound HTTPS (port 443) connectivity to:

- update.code.visualstudio.com
- vscode.download.prss.microsoft.com

By default, the Remote - SSH will attempt to download on the remote host, and fail back to downloading VS Code Server locally and transferring it remotely once a connection is established. You can change this behavior with the setting(remote.SSH.localServerDownload) setting to always download locally and then transfer it, or to never download locally.

You can install extensions manually without an internet connection using the Extensions: Install from VSIX... command, but if you use the extension panel to install extensions, your local machine and VS Code Server will need outbound HTTPS (port 443) access to:

- marketplace.visualstudio.com
- *.gallerycdn.vsassets.io (Azure CDN)

Finally, some extensions (like C#) download secondary dependencies from download.microsoft.com or download.visualstudio.microsoft.com. Others (like [Visual Studio Live Share](https://learn.microsoft.com/visualstudio/liveshare/reference/connectivity#requirements-for-connection-modes)) may have additional connectivity requirements. Consult the extension's documentation for details if you run into trouble.

All other communication between the server and the VS Code client is accomplished through the authenticated, secure SSH tunnel.

## Can I use local tools on source code sitting on the remote SSH host?

Yes. Typically this is done [using SSHFS](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) or by [using rsync](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) to get a copy of the files on your local machine. SSHFS mounts the remote filesystem is ideal for scenarios where you need to edit individual files or browse the source tree and requires no sync step to use. However, it is not ideal for using something like a source control tool that bulk manages files. In this case, the rsync approach is better since you get a complete copy of the remote source code on your local machine. See [Tips and Tricks](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) for details.

## Can I use VS Code when I only have SFTP/FTP filesystem access to my remote host (no shell access)?

Some cloud platforms only provide remote filesystem access for developers rather than direct shell access. VS Code Remote Development was not designed with this use case in mind since it negates the performance and user experience benefits.

However, this use case can typically be handled by combining extensions like [SFTP](https://marketplace.visualstudio.com/items?itemName=liximomo.sftp) with remote debugging features for [Node.js](by-subject/vscode-docs/docs/vscode-docs-docs-nodejs-nodejs-debugging.md), [Python](by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging.md), [C#](https://marketplace.visualstudio.com/items?itemName=ms-dotnettools.csharp), or others.

## As an extension author, what do I need to do?

The VS Code extension API abstracts away local/remote details so most extensions will work without modification. However, given extensions can use any node module or runtime they want, there are situations where adjustments may need to be made. We recommend you test your extension to be sure that no updates are required. See [Supporting Remote Development](by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions.md) for details.

## Questions or feedback

- See [Tips and Tricks](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) or the [FAQ](by-subject/vscode-docs/docs/vscode-docs-docs-remote-faq.md).
- Search on [Stack Overflow](https://stackoverflow.com/questions/tagged/vscode-remote).
- Add a [feature request](https://aka.ms/vscode-remote/feature-requests) or [report a problem](https://aka.ms/vscode-remote/issues/new).
- Contribute to [our documentation](https://github.com/microsoft/vscode-docs) or [VS Code itself](https://github.com/microsoft/vscode).
- See our [CONTRIBUTING](https://aka.ms/vscode-remote/contributing) guide for details.
