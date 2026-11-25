---
title: "Command Line Interface (CLI): Prepare a new agent session draft"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/command-line.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Command Line Interface (CLI): Prepare a new agent session draft."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-command-line.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-command-line-4.md
---

# Command Line Interface (CLI)

> Source: https://code.visualstudio.com/docs/configure/command-line.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Command Line Interface (CLI): Prepare a new agent session draft.

## Prepare a new agent session draft

Use an agents/new URL to open the Agents window with a prompt and workspace ready for review:

```text
vscode://agents/new?prompt=<url-encoded-prompt>&workspace=<url-encoded-folder-uri>
```

Both query parameters are optional:

* prompt adds decoded text to the New Session composer.
* workspace selects the folder URI for the session. If you omit this parameter, the draft uses No Workspace.

URL-encode each query parameter value. For example, this URL prepares a draft chat without a workspace:

```text
vscode://agents/new?prompt=Explain%20how%20this%20project%20runs%20its%20tests.%20Do%20not%20run%20anything%20yet.
```

Opening the URL doesn't submit the prompt. Review or edit the draft, and then send it when you're ready. If the new-session composer already contains a draft, VS Code preserves it instead of replacing it with the URL contents.

You can use the URL in applications such as browsers or file explorers that can parse and redirect the URL. For example, on Windows, you could pass a vscode:// URL directly to the Windows Explorer or to the command line as start vscode://{full path to file}.

vscode url in Windows Explorer

> [!NOTE]
> If you are using VS Code [Insiders](https://code.visualstudio.com/insiders) builds, the URL prefix is vscode-insiders:// (for example, vscode-insiders://file/{full path to file}). To launch the desktop app through an HTTPS link, use https://vscode.dev/redirect?url=<url-encoded-vscode-URL>.

## Next steps

Read on to find out about:

* [Integrated Terminal](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md) - Run command-line tools from inside VS Code.
* [Basic Editing](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) - Learn the basics of the VS Code editor.
* [Code Navigation](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md) - VS Code lets you quickly understand and move through your source code.

## Common questions

### 'code' is not recognized as an internal or external command

Your OS cannot find the VS Code binary code on its path. The VS Code Windows and Linux installations should have installed VS Code on your path. Try uninstalling and reinstalling VS Code. If code is still not found, consult the platform-specific setup topics for [Windows](by-subject/vscode-docs/docs/vscode-docs-docs-setup-windows.md) and [Linux](by-subject/vscode-docs/docs/vscode-docs-docs-setup-linux.md).

On macOS, you need to manually run the Shell Command: Install 'code' and optionally 'copilot' commands in PATH command (available through the Command Palette kb(workbench.action.showCommands)). Consult the [macOS](by-subject/vscode-docs/docs/vscode-docs-docs-setup-mac.md) specific setup topic for details.

### How do I get access to a command line (terminal) from within VS Code?

VS Code has an [Integrated Terminal](by-subject/vscode-docs/docs/vscode-docs-docs-terminal-basics.md) where you can run command-line tools from within VS Code.

### Can I specify the settings location for VS Code in order to have a portable version?

Not directly through the command line, but VS Code has a [Portable Mode](by-subject/vscode-docs/docs/vscode-docs-docs-setup-portable.md), which lets you keep settings and data in the same location as your installation, for example, on a USB drive.

### How do I detect when a shell was launched by VS Code?

When VS Code starts up, it may launch a shell in order to source the "shell environment" to help set up tools. This will launch an interactive login shell and fetch its environment. Depending on your shell setup, this may cause problems. For example, it may be unexpected that the shell is launched as an interactive session, which VS Code needs in order to try to align $PATH with the exact value in a user created terminal.

Whenever VS Code launches this initial shell, VS Code sets the variable VSCODE_RESOLVING_ENVIRONMENT to 1. If your shell or user scripts need to know if they are being run in the context of this shell, you can check the VSCODE_RESOLVING_ENVIRONMENT value.
