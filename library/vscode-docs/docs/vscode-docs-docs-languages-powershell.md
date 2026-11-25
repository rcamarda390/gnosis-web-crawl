---
title: "PowerShell in Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/powershell.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use PowerShell in Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-powershell-2.md
---

# PowerShell in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/powershell.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use PowerShell in Visual Studio Code.

[PowerShell][24] is a task-based command-line shell and scripting language built on [.NET][23] that
provides a powerful toolset for administrators on any platform.

The Microsoft [PowerShell][31] extension for Visual Studio Code (VS Code) provides rich language
support and capabilities such as syntax completions, definition tracking, and linting for
PowerShell. The extension should work everywhere VS Code is supported using
[PowerShell 7+ currently supported versions][17].

Support for Windows PowerShell 5.1 is provided on a best effort basis. [.NET Framework 4.8][18] or
higher is required.

[VS Code Remote Development][13] Environments, including [GitHub Codespaces][19] and
[VS Code Server][14] are supported.

> [!IMPORTANT]
> [Visual Studio Code for the Web][12] is only supported for limited functionality such as basic
> syntax highlighting, as the PowerShell engine can't run in this environment.

We actively test the following configurations:

- Windows Server 2022 with Windows PowerShell 5.1 and PowerShell 7+
- macOS 14.7 with PowerShell 7+
- Ubuntu 24.04 with PowerShell 7+

On Windows, we also test with and without Constrained Language Mode enabled.

## Installing the PowerShell extension

The PowerShell extension can be installed from the Visual Studio Code Marketplace by clicking the
[Install Button][44]. You can also install the PowerShell extension from within VS Code by opening
the Extensions view with keyboard shortcut kb(workbench.view.extensions), typing _PowerShell_,
and selecting the PowerShell extension:

![PowerShell extension][40]

## Major features

- [Syntax highlighting][20]
- Advanced built-in [code snippets][08]
- [IntelliSense][05] for cmdlets and more
- [Problems][09] reported by [PowerShell Script Analyzer][11]
- [Go to Definition][02] of cmdlets, variables, classes and more
- [Find References][04] of cmdlets, variables, classes and more
- Document and Workspace [Symbol Navigation][03]
- Symbol-based [Outline View][10]
- Run selected PowerShell code in current terminal using kbstyle(F8)
- Launch online help for the symbol under the cursor using kbstyle(Ctrl + F1)
- PowerShell [Debugger][29] integration
- An Extension Terminal that can interact with the debugger (try Set-PSBreakpoint!)
- PowerShell ISE theme available in the [theme picker][07]
- Also try ISE mode using kb(workbench.action.showCommands) then search for "Enable ISE Mode"

## Debugging

The PowerShell extension uses the built-in [debugging interface][01] of VS Code to allow for
debugging of PowerShell scripts and modules. For more information about debugging PowerShell, see
[Using VS Code][29].

## Multi-version support

You can configure the PowerShell extension to use any supported version of PowerShell installed on
your machine by following [these instructions][28].

Or run the PowerShell: Show Session Menu command from the Command Palette
(kb(workbench.action.showCommands)).

## CodeLens support

CodeLenses are a VS Code feature to provide actionable, contextual information that's displayed
within the source code.

CodeLens features include:

- Pester Run tests and Debug tests.

  ![Pester CodeLens Integration][39]

- Pester symbol support

  <video src="images/powershell/codeLensPesterSymbol.mp4" title="Video showing CodeLens support for Pester symbols." autoplay loop controls muted></video>

- Function, variable, class, and other symbol references

  CodeLens reference support shows the number of times a symbol is referenced within your
  code and allows you to jump to specific references.

  <video src="images/powershell/codeLensFuncRef.mp4" title="Video showing CodeLens reference navigation for PowerShell symbols." autoplay loop controls muted></video>
