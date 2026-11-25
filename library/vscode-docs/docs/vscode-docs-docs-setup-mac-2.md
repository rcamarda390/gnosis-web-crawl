---
title: "Installing Visual Studio Code on macOS: Touch Bar support"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/setup/mac.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Installing Visual Studio Code on macOS: Touch Bar support."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-mac.md
---

# Installing Visual Studio Code on macOS

> Source: https://code.visualstudio.com/docs/setup/mac.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installing Visual Studio Code on macOS: Touch Bar support.

## Touch Bar support

VS Code adds these Touch Bar actions on supported Macs:

* Editor history navigation.
* The Debug toolbar for controlling the debugger.

Screenshot showing VS Code Touch Bar actions on macOS.

## After installation

After you install VS Code, finish setup for your development workflow:

* [Install additional components](by-subject/vscode-docs/docs/vscode-docs-docs-setup-additional-components.md), including Git, Node.js, TypeScript, language runtimes, and command-line tools.
* [Install extensions from the Visual Studio Marketplace](https://marketplace.visualstudio.com/VSCode) to add themes, formatters, debuggers, and language support.
* [Set up GitHub Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md) to use AI features in VS Code.
* [Start the VS Code tutorial](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-editor-tutorial.md) for a hands-on tour of the user interface and key features.

## Common questions

<details>
<summary>Why does Visual Studio Code ask for access to my calendar?</summary>

On macOS Mojave, dialogs might say "Visual Studio Code would like to access your calendar, contacts, or photos." These dialogs come from macOS privacy protections and are not specific to VS Code. Select Don't Allow because VS Code does not need access to those folders.

</details>

<details>
<summary>VS Code fails to update</summary>

If VS Code doesn't update after restart, macOS might have set it under quarantine. Follow the steps in [issue #7426](https://github.com/microsoft/vscode/issues/7426#issuecomment-425093469) to resolve the issue.

</details>

<details>
<summary>Does VS Code run on Apple silicon machines?</summary>

Yes. VS Code supports macOS Arm64 builds that run on Macs with Apple silicon. Install the Universal build, which includes both Intel and Apple silicon builds, or install one of the platform-specific builds.

</details>
