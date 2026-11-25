---
title: "Installing Visual Studio Code on Windows: After installation"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/setup/windows.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Installing Visual Studio Code on Windows: After installation."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-windows.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-windows-2.md
---

# Installing Visual Studio Code on Windows

> Source: https://code.visualstudio.com/docs/setup/windows.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installing Visual Studio Code on Windows: After installation.

## After installation

After you install VS Code, finish setup for your development workflow:

* [Install additional components](by-subject/vscode-docs/docs/vscode-docs-docs-setup-additional-components.md), including Git, Node.js, TypeScript, language runtimes, and command-line tools.
* [Install extensions from the Visual Studio Marketplace](https://marketplace.visualstudio.com/VSCode) to add themes, formatters, debuggers, and language support.
* [Set up GitHub Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md) to use AI features in VS Code.
* [Start the VS Code tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-editor-tutorial.md) for a hands-on tour of the user interface and key features.

## Common questions

<details>
<summary>I'm having trouble with the installer</summary>

Use the [ZIP archive](https://code.visualstudio.com/download) instead of the installer. To use this installation method, unzip VS Code in your AppData\Local\Programs folder.

</details>

<details>
<summary>The 'code' command is not recognized in the terminal</summary>

If running code or code --version returns an error such as 'code' is not recognized as an internal or external command:

1. Close and reopen your terminal or command prompt window. Newly added environment variables are only available in terminal windows opened after the installation completes.
2. Ensure that the Add to PATH option was selected during installation. You can run the VS Code installer again and verify that Add to PATH is checked on the Select Additional Tasks step.
3. Verify that the VS Code bin folder is listed in your PATH environment variable:
   * For User setup: %LOCALAPPDATA%\Programs\Microsoft VS Code\bin
   * For System setup: C:\Program Files\Microsoft VS Code\bin

</details>

<details>
<summary>Unable to run as admin when AppLocker is enabled</summary>

With the introduction of process sandboxing, running as administrator is currently unsupported when AppLocker is configured due to a runtime sandbox limitation. Read the [VS Code sandbox blog post](https://code.visualstudio.com/blogs/2022/11/28/vscode-sandbox) for more information.

If your work requires VS Code to run from an elevated terminal:

1. In VS Code, run the Preferences: Configure Runtime Arguments command in the Command Palette (kb(workbench.action.showCommands)).

    This command opens an argv.json file to configure runtime arguments for VS Code. The file might already contain default arguments.

1. Add "disable-chromium-sandbox": true to the argv.json file.

1. Restart VS Code. VS Code can then run from an elevated terminal.

Subscribe to [issue #122951](https://github.com/microsoft/vscode/issues/122951) to receive updates.

</details>

## Common questions (cont. 1)

<details>
<summary>Working with UNC paths</summary>

As of version 1.78.1, VS Code on Windows only opens UNC paths that are either approved by the user on startup or whose host name is configured through the setting(security.allowedUNCHosts) setting. UNC paths begin with a leading \\.

If your workflow relies on UNC paths in VS Code, use one of these options:

* Configure the host with the setting(security.allowedUNCHosts) setting. For example, add server-a when opening a path such as \\server-a\path.
* [Map the UNC path as a network drive](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/file-sharing-over-a-network-in-windows#bkmk_map_network_drive), and use the drive letter instead of the UNC path.
* Define a global environment variable named NODE_UNC_HOST_ALLOWLIST with a backslash-separated list of permitted host names. For example, server-a\server-b permits the hosts server-a and server-b.

> [!NOTE]
> If a remote extension connects to a remote workspace, such as with SSH, configure setting(security.allowedUNCHosts) on the remote machine, not on the local machine.

This change improves security when using VS Code with UNC paths. See the associated [security advisory](https://github.com/microsoft/vscode/security/advisories/GHSA-mmfh-4pv3-39hr) for more information.

</details>
