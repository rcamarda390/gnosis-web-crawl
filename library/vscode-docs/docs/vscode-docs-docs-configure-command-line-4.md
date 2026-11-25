---
title: "Command Line Interface (CLI): Create remote tunnel"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/command-line.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Command Line Interface (CLI): Create remote tunnel."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-command-line.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-command-line-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-command-line-5.md
---

# Command Line Interface (CLI)

> Source: https://code.visualstudio.com/docs/configure/command-line.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Command Line Interface (CLI): Create remote tunnel.

## Create remote tunnel

VS Code integrates with other [remote environments](by-subject/vscode-docs/docs/vscode-docs-docs-remote-remote-overview.md) to become even more powerful and flexible. Our goal is to provide a cohesive experience that allows you to manage both local and remote machines from one, unified CLI.

The Visual Studio Code [Remote - Tunnels](https://marketplace.visualstudio.com/items?itemName=ms-vscode.remote-server)  extension lets you connect to a remote machine, like a desktop PC or VM, via a secure tunnel. Tunneling securely transmits data from one network to another. You can then securely connect to that machine from anywhere, without the requirement of SSH.

We've built functionality into the code CLI that will initiate tunnels on remote machines. You can run:

```bash
code tunnel
```

to create a tunnel on your remote machine. You may connect to this machine through a web or desktop VS Code client.

You can review the other tunneling commands by running code tunnel -help:

Output of tunnel help CLI command

As you may need to run the CLI on a remote machine that can't install VS Code Desktop, the CLI is also available for standalone install on the [VS Code download page](https://code.visualstudio.com/insiders/).

For more information on Remote Tunnels, you can review the [Remote Tunnels documentation](by-subject/vscode-docs/docs/vscode-docs-docs-remote-tunnels.md).

## Opening VS Code with URLs

You can also open projects and files using the platform's URL handling mechanism. Use the following URL formats to:

Open a project

```bash
vscode://file/{full path to project}/

vscode://file/c:/myProject/
```

Open a file

```bash
vscode://file/{full path to file}

vscode://file/c:/myProject/package.json
```

Open a file to line and column

```bash
vscode://file/{full path to file}:line:column

vscode://file/c:/myProject/package.json:5:10
```

Open the Settings editor

```bash
vscode://settings/{setting-id}

vscode://settings/editor.wordWrap
```

Clone a Git repository

```bash
vscode://vscode.git/clone?url={url-encoded repository URL}

vscode://vscode.git/clone?url=https%3A%2F%2Fgithub.com%2Fmicrosoft%2Fvscode.git
```

Open an extension in the Extensions view

```bash
vscode:extension/{publisher}.{extensionName}

vscode:extension/ms-python.python
```

Send a request to an extension (URI handler)

Extensions can register a custom URI handler using the vscode.window.registerUriHandler API to handle incoming deep links from external websites or tools, such as OAuth authentication callbacks. The URL authority matches the extension ID ({publisher}.{extensionName}):

```bash
vscode://{publisher}.{extensionName}/{path}?{query}

vscode://vscode-samples.uri-handler-sample/hello?name=world
```

Learn more about registering URI handlers in the [Extension API documentation](by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions.md).

Open a remote resource

```bash
vscode://vscode-remote/{remoteName}+{authority}/{path}
```

For example, to open a remote SSH host or a container path in a remote workspace.
