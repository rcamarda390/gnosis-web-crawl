---
title: "Remote Development Tips and Tricks"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Remote Development Tips and Tricks."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting-2.md
---

# Remote Development Tips and Tricks

> Source: https://code.visualstudio.com/docs/remote/troubleshooting.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Remote Development Tips and Tricks.

This article covers troubleshooting tips and tricks for each of the Visual Studio Code [Remote Development](https://aka.ms/vscode-remote/download/extension) extensions. See the [SSH](by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh.md), [Containers](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-containers.md), and [WSL](by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl.md) articles for details on setting up and working with each specific extension. Or try the introductory [Tutorials](by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh-tutorial.md) to help get you running quickly in a remote environment.

For tips and questions about [GitHub Codespaces](https://github.com/features/codespaces), see the [GitHub Codespaces documentation](https://docs.github.com/github/developing-online-with-codespaces).

## SSH tips

SSH is powerful and flexible, but this also adds some setup complexity. This section includes some tips and tricks for getting the Remote - SSH extension up and running in different environments.

## Customize AI Chat Responses

[Custom instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md) enable you to describe common guidelines or rules to get responses that match your specific coding practices and tech stack.

You can use custom instructions to give Copilot more information about the type of remote environment you're connected to (like what kind of languages or toolchains are installed). You can use a copilot-instructions.md file just as you would locally. There are [additional instruction configuration steps](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-tips-and-tricks.md) you can take when using a dev container too.

## Configuring the $EDITOR variable

For macOS / linux remote hosts, add this snippet to your shell configuration file (like .bashrc or .zshrc)

```bash
if [ "$VSCODE_INJECTION" = "1" ]; then
    export EDITOR="code --wait" # or 'code-insiders' if you're using VS Code Insiders
fi
```

For Windows hosts, here is the equivalent PowerShell:

```powershell
if ($env:VSCODE_INJECTION -eq "1") {
    $env:EDITOR = "code --wait"  # or 'code-insiders' for VS Code Insiders
}
```

Now running a terminal command that uses the $EDITOR variable, like git commit, will open the file in VS Code instead of the default terminal-based editor (like vim or nano).

## Configuring key based authentication

[SSH public key authentication](https://www.ssh.com/ssh/public-key-authentication) is a convenient, high security authentication method that combines a local "private" key with a "public" key that you associate with your user account on an SSH host. This section will walk you through how to generate these keys and add them to a host.

> Tip: PuTTY for Windows is not a supported client, but you can convert your PuTTYGen keys.
