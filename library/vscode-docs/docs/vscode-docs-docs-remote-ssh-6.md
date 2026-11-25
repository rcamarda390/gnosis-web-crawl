---
title: "Remote Development using SSH: Known limitations"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/ssh.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Remote Development using SSH: Known limitations."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh-5.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-ssh-7.md
---

# Remote Development using SSH

> Source: https://code.visualstudio.com/docs/remote/ssh.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Remote Development using SSH: Known limitations.

## Known limitations

### Remote - SSH limitations

- Using key based authentication is recommended. Passwords and other tokens entered for [alternate authentication methods](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) are not saved.
- Alpine Linux and non-glibc based Linux SSH hosts are not supported.
- Older (community supported) Linux distributions require workarounds to install the [needed prerequisites](by-subject/vscode-docs/docs/vscode-docs-docs-remote-linux.md).
- PuTTY is not supported on Windows.
- If you clone a Git repository using SSH and your SSH key has a passphrase, VS Code's pull and sync features may hang when running remotely. Either use an SSH key without a passphrase, clone using HTTPS, or run git push from the command line to work around the issue.
- See [here for a list of active issues](https://aka.ms/vscode-remote/ssh/issues) related to SSH.

### Container Tools Extension limitations

If you are using the Container Tools or Kubernetes extension from a WSL, Remote - Tunnels or Remote - SSH window, using the Attach Visual Studio Code context menu action in the Container Explorer or Kubernetes view will ask to pick from the available containers a second time.

### Extension limitations

Many extensions will work on remote SSH hosts without modification. However, in some cases, certain features may require changes. If you run into an extension issue, there is [a summary of common problems and solutions](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) that you can mention to the extension author when reporting the issue.

In addition, some extensions installed on ARMv7l (AArch32) / ARMv8l (AArch64) devices may not work due to native modules or runtimes in the extension that only support x86_64. In these cases, the extensions would need to opt in to supporting these platforms by compiling / including binaries for ARMv7l / ARMv8l.

## How do I set up an SSH client on ...?

See [Installing a supported SSH client](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) for details.

## How do I set up an SSH server on ...?

See [Installing a supported SSH server](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) for details on setting up an SSH server for your host.

## Can I sign in to my SSH server with another/additional authentication mechanism like a password?

Yes, you should be prompted to enter your token or password automatically. However, passwords are not saved, so using [key based authentication](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) is typically more convenient.

## How do I fix SSH errors about "bad permissions"?

See [Fixing SSH file permission errors](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) for details on resolving these types of errors.

## What Linux packages / libraries need to be installed on remote SSH hosts?

Most Linux distributions will not require additional dependency installation steps. For SSH, Linux hosts need to have Bash (/bin/bash), tar, and either curl or wget installed and those utilities could be missing from certain stripped down distributions. Remote Development also requires kernel >= 3.10, glibc >=2.17, libstdc++ >= 3.4.18. Only glibc-based distributions are supported currently, so by extension [Alpine Linux](https://alpinelinux.org) is not supported.

See [Linux Prerequisites](by-subject/vscode-docs/docs/vscode-docs-docs-remote-linux.md) for details.
