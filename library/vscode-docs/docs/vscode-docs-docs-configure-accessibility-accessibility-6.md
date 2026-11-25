---
title: "Accessibility: Current known issues"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/configure/accessibility/accessibility.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Accessibility: Current known issues."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-accessibility-5.md
---

# Accessibility

> Source: https://code.visualstudio.com/docs/configure/accessibility/accessibility.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Accessibility: Current known issues.

## Current known issues

VS Code has some known accessibility issues, depending on the platform. For the full list, go to [VS Code accessibility issues](https://github.com/microsoft/vscode/issues?q=is%3Aopen+is%3Aissue+label%3Aaccessibility).

### macOS

The editor includes screen reader support for VoiceOver.

### Linux

VS Code works well with the Orca screen reader. If Orca in your Linux distribution does not read the editor content:

* Make sure to have the setting "editor.accessibilitySupport": "on" in VS Code. You can do this using settings, or by running the Show Accessibility Help command and pressing kbstyle(Ctrl+E) to turn on accessibilitySupport.
* If Orca is still silent, try setting ACCESSIBILITY_ENABLED=1 as an environment variable.

After you enable that setting, VS Code should work with the Orca screen reader.

## Next steps

Read on to find out about:

* [Voice interactions](by-subject/vscode-docs/docs/vscode-docs-docs-configure-accessibility-voice.md) - Learn how to use voice commands in VS Code.
* [Visual Studio Code User Interface](by-subject/vscode-docs/docs/vscode-docs-docs-editing-getting-started-userinterface.md) - A quick orientation to VS Code.
* [Basic Editing](by-subject/vscode-docs/docs/vscode-docs-docs-editing-codebasics.md) - Learn about the powerful VS Code editor.
* [Code Navigation](by-subject/vscode-docs/docs/vscode-docs-docs-editing-editingevolved.md) - Move quickly through your source code.
