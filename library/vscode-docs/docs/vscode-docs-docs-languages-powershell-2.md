---
title: "PowerShell in Visual Studio Code: PSScriptAnalyzer integration"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/powershell.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use PowerShell in Visual Studio Code: PSScriptAnalyzer integration."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-powershell.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-powershell-3.md
---

# PowerShell in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/powershell.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use PowerShell in Visual Studio Code: PSScriptAnalyzer integration.

## PSScriptAnalyzer integration

[PSScriptAnalyzer][30] is a PowerShell module that provides a static source code checker for modules
and scripts. PSScriptAnalyzer has rules that verify the quality of PowerShell code. These rules
are based on PowerShell best practices identified by the PowerShell Team and the community.
PSScriptAnalyzer generates diagnostic records (errors and warnings) to inform users about
potential code defects and suggests possible solutions for improvements.

The PowerShell extension includes PSScriptAnalyzer by default, and automatically performs
analysis on PowerShell script files you edit in VS Code.

PSScriptAnalyzer comes with a collection of built-in rules that check various aspects of
PowerShell source code such as presence of uninitialized variables, usage of PSCredential type,
usage of Invoke-Expression, and others. The module also allows you to include or exclude specific
rules.

To disable PSScriptAnalyzer, open your settings (kb(workbench.action.openSettings)), browse
Extensions, select the PowerShell extension, and deselect the checkbox for Script
Analysis: Enable (powershell.scriptAnalysis.enable).

![PSScriptAnalyzer Settings][42]

PSScriptAnalyzer also provides code formatting. You can invoke automatic document formatting
with the Format Document command or the (kb(editor.action.formatDocument)) keyboard shortcut.

## Pester integration

[Pester][33] is a framework for running unit tests to execute and Windows PowerShell 5.1 comes with
Pester 3.40 preinstalled. To update Pester or to install the latest version on other
platforms, follow the [Pester installation instructions][34].

## PowerShell extension settings

You can customize VS Code [settings][06] from the File > Preferences > Settings menu item.

You can also select the gear icon located in the lower left corner of the Activity Bar.

![codeGear][36]

You can also use the keyboard shortcut kb(workbench.action.openSettings) to open your settings.
You can still open the settings.json file using Preferences: Open User Settings (JSON) command from
the Command Palette (kb(workbench.action.showCommands)) or by changing the default settings editor
with the "workbench.settings.editor" setting.

Go to [User and Workspace settings][06] for more information on configuring VS Code settings.

### Types.ps1xml and Format.ps1xml files

PowerShell .ps1xml files are used to extend the type system and define output formatting. For more
information on these files, see the official PowerShell documentation on [Types.ps1xml][26] and
[Format.ps1xml][25]. You can get IntelliSense features when authoring .ps1xml files by installing
the [XML extension by Red Hat][32]. After installing, add this configuration to your user settings:

```json
"xml.fileAssociations": [
  {
    "systemId": "https://raw.githubusercontent.com/PowerShell/PowerShell/master/src/Schemas/Format.xsd",
    "pattern": "**/*.Format.ps1xml"
  },
  {
    "systemId": "https://raw.githubusercontent.com/PowerShell/PowerShell/master/src/Schemas/Types.xsd",
    "pattern": "**/*.Types.ps1xml"
  }
]
```

This configuration tells the XML extension to use the official XML schemas from the PowerShell
repository for all .ps1xml files. Configuring these schemas enables the following features in
ps1xml files:

- Syntax error reporting
- Schema validation
- Tag and attribute completion
- Autoclose tags
- Symbol highlighting
- Document folding
- Document symbols and outline
- Renaming support
- Document formatting

## Example scripts

Example scripts are included with the extension and can be found at the following path.

~/.vscode/extensions/ms-vscode.PowerShell-<version>/examples

To open or view the examples in VS Code, run the following from your PowerShell command prompt:

```powershell
code (Get-ChildItem ~\.vscode\extensions\ms-vscode.PowerShell-*\examples)[-1]
```

You can also open the examples from the Command Palette (kb(workbench.action.showCommands)) with
the PowerShell: Open Examples Folder command.

![Open PowerShell Examples][43]
