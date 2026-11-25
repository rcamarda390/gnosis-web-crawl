---
title: "Download and install Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/getstarted/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Download and install Visual Studio Code."
relates_to:
---

# Download and install Visual Studio Code

> Source: https://code.visualstudio.com/docs/getstarted/overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Download and install Visual Studio Code.

Install Visual Studio Code on Windows, macOS, or Linux, then open the application and choose where to start.

AI features are optional. You don't need an account to use the core editor.

Already installed? [Get to know VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-getstarted-what-is-vscode.md) or go directly to a hands-on starting path.

## Install VS Code

Review the [system requirements](https://code.visualstudio.com/docs/supporting/requirements.md) before installing. On a managed device, check your organization's installation policies or contact your administrator.

{% tabs id="os" %}
{% tab label="Windows" %}

1. Download the [Windows User Installer](https://code.visualstudio.com/download) (.exe).
1. Run the installer and follow the prompts.
1. Open VS Code from the Start menu.

User setup doesn't require administrator permissions. For System setup, ZIP archives, or command-line setup, see the [Windows installation guide](by-subject/vscode-docs/docs/vscode-docs-docs-setup-windows.md).

{% /tab %}
{% tab label="macOS" %}

1. Download the [macOS .dmg installer](https://code.visualstudio.com/download).
1. Open the .dmg file and drag Visual Studio Code.app to the Applications folder.
1. Open VS Code from the Applications folder or Spotlight.

For command-line setup and other options, see the [macOS installation guide](by-subject/vscode-docs/docs/vscode-docs-docs-setup-mac.md).

{% /tab %}
{% tab label="Linux" %}

Choose the package for your distribution. Replace <file> with the downloaded package's file name and run the installation command from the folder containing it.

* Debian or Ubuntu
     1. Download the .deb package from the [VS Code download page](https://code.visualstudio.com/download).
     1. Install it with sudo apt install ./<file>.deb.

* Fedora or RHEL
     1. Download the .rpm package from the [VS Code download page](https://code.visualstudio.com/download).
     1. Install it with sudo dnf install ./<file>.rpm.

Open VS Code from your desktop's applications menu. For package repositories, automatic updates, Snap, and other options, see the [Linux installation guide](by-subject/vscode-docs/docs/vscode-docs-docs-setup-linux.md).

{% /tab %}
{% /tabs %}

The download page provides Stable builds. To try upcoming changes, install [Insiders](https://code.visualstudio.com/insiders), which runs alongside Stable.

For installation and update troubleshooting, see the [VS Code FAQ](https://code.visualstudio.com/docs/supporting/faq.md).

## Open your code

Select File > Open Folder to open an existing project folder or a new folder you created. You can also [clone a repository](by-subject/vscode-docs/docs/vscode-docs-docs-sourcecontrol-repos-remotes.md). When the folder and its files appear in the Explorer, your project is open.

If prompted, only trust projects from sources you know. [Workspace Trust](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md) lets you browse unfamiliar projects in Restricted Mode.

## Enable AI features

To try AI, follow the [GitHub Copilot setup guide](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md), which covers sign-in, account access, and usage. For other providers and access options, [explore AI in VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-agents-overview.md). Your organization might restrict the available AI features.

## Next steps

<div class="card-grid">
    <a class="card" href="/docs/getstarted/what-is-vscode">
        <i class="codicon codicon-book" aria-hidden="true"></i>
        <div>
            <p><strong>Get to know VS Code</strong></p>
            <p>Understand how projects, language tools, and optional AI fit together.</p>
        </div>
    </a>
    <a class="card" href="/docs/editing/getting-started/editor-tutorial">
        <i class="codicon codicon-tools" aria-hidden="true"></i>
        <div>
            <p><strong>Learn the editor</strong></p>
            <p>Create, edit, preview, and debug a small app without AI.</p>
        </div>
    </a>
    <a class="card" href="/docs/agents/quickstart">
        <i class="codicon codicon-hubot" aria-hidden="true"></i>
        <div>
            <p><strong>Try an AI agent</strong></p>
            <p>Build and validate a small app with an agent, then review the changes.</p>
        </div>
    </a>
</div>
