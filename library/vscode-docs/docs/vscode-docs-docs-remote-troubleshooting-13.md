---
title: "Remote Development Tips and Tricks: Extension tips"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Remote Development Tips and Tricks: Extension tips."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting-12.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting-14.md
---

# Remote Development Tips and Tricks

> Source: https://code.visualstudio.com/docs/remote/troubleshooting.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Remote Development Tips and Tricks: Extension tips.

## Extension tips

While many extensions will work unmodified, there are a few issues that can prevent certain features from working as expected. In some cases, you can use another command to work around the issue, while in others, the extension may need to be modified. This section provides a quick reference for common issues and tips on resolving them. You can also refer to the main extension article on [Supporting Remote Development](by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions.md) for an in-depth guide on modifying extensions to support remote extension hosts.

## Resolving errors about missing dependencies

Some extensions rely on libraries not found in the basic install of certain WSL Linux distributions. You can add additional libraries into your Linux distribution by using its package manager. For Ubuntu and Debian based distributions, run sudo apt-get install <package> to install the needed libraries. Check the documentation for your extension or the runtime that is mentioned in the error message for additional installation details.

## Local absolute path settings fail when applied remotely

VS Code's local user settings are reused when you connect to a remote endpoint. While this keeps your user experience consistent, you may need to vary absolute path settings between your local machine and each host / container / WSL since the target locations are different.

Resolution: You can set endpoint-specific settings after you connect to a remote endpoint by running the Preferences: Open Remote Settings command from the Command Palette (kbstyle(F1)) or by selecting the Remote tab in the Settings editor. These settings will override any local settings you have in place whenever you connect.

## Need to install local VSIX on remote endpoint

Sometimes you want to install a local VSIX on a remote machine, either during development or when an extension author asks you to try out a fix.

Resolution: Once you have connected to an SSH host, container, or WSL, you can install the VSIX the same way you would locally. Run the Extensions: Install from VSIX... command from the Command Palette (kbstyle(F1)). You may also want to add "extensions.autoUpdate": false to settings.json to prevent auto-updating to the latest Marketplace version. See [Supporting Remote Development](by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions.md) for more information on developing and testing extensions in a remote environment.

## Browser does not open locally

Some extensions use external node modules or custom code to launch a browser window. Unfortunately, this may cause the extension to launch the browser remotely instead of locally.

Resolution: The extension can use the vscode.env.openExternal API to resolve this problem. See the [extension author's guide](by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions.md) for details.

## Clipboard does not work

Some extensions use node modules like clipboardy to integrate with the clipboard. Unfortunately, this may cause the extension to incorrectly integrate with the clipboard on the remote side.

Resolution: The extension can switch to the VS Code clipboard API to resolve the problem. See the [extension author's guide](by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions.md) for details.

## Cannot access local web server from browser or application

When working inside a container, SSH host, or through GitHub Codespaces, the port the browser is connecting to may be blocked.

Resolution: Extensions can use the vscode.env.openExternal or vscode.env.asExternalUri APIs (which automatically forwards localhost ports) to resolve this problem. See the [extension author's guide](by-subject/vscode-docs/api/vscode-docs-api-advanced-topics-remote-extensions.md) for details. As a workaround, use the Forward a Port command to do so manually.
