---
title: "C# Dev Kit FAQ: How do I collect logs for troubleshooting issues with Test Explorer?"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use C# Dev Kit FAQ: How do I collect logs for troubleshooting issues with Test Explorer?."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-cs-dev-kit-faq.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-cs-dev-kit-faq-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-cs-dev-kit-faq-6.md
---

# C# Dev Kit FAQ

> Source: https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use C# Dev Kit FAQ: How do I collect logs for troubleshooting issues with Test Explorer?.

## How do I collect logs for troubleshooting issues with Test Explorer?

If you are encountering issues with Test Explorer, you can enable diagnostic logging to gather more information for troubleshooting:

1. Increase Test Explorer verbosity:
    Navigate to the C# Dev Kit settings and increase the Test Explorer Verbosity setting from minimal to diagnostic. This will generate more detailed logs.
2. Check the Output Window:
    Open the Output window in Visual Studio Code, and select C# Dev Kit - Test Explorer from the dropdown. Diagnostic messages will appear with a [dev] prefix.
3. Collect the following information:
   When reporting an issue, ensure you include:
   - The diagnostic logs from the Output window.
   - Your operating system and version (for example, Windows 10, macOS 13).
   - The version of the C# Dev Kit extension you are using. Go to the Extensions view, and hover over the extension to view the version information.

This information will help in diagnosing and resolving the issue more efficiently.

## Debugger

### When I F5, nothing happens

Make sure you have a C# project open or that the active document is a .cs or .razor file. If the debugger still fails to load, make sure that both the C# Dev Kit and the C# extensions have been activated.

### When I F5, it asks me to "Select a Debugger". How do I know which one to pick?

If you're trying to debug .NET Console Applications, Blazor Server Apps, Blazor WebAssembly, or Web Applications, make sure to select the C# option. The other options may be part of other extensions such as Node for JavaScript debugging or Python for Python debugging, and are not part of C# Dev Kit.

### When I F5, it prompts me to input a password (macOS only)
macOS has Developer Mode disabled by default and prompts a password to protect the user if a program wants to be used as a debugger.

If you wish to disable these prompts, you can run the following commands:
- DevToolsSecurity --enable
- sudo dscl . append /Groups/_developer GroupMembership $USER

### Why is debugging not working?

If you're trying to debug a library or a test project, it's likely that you'll need to take some extra steps to ensure that your code is properly debugged. To debug a library, you can create a console or web application that interacts with the library. For a test project, you can use the Test Explorer to debug your code effectively.

### While debugging, my breakpoints aren't binding

The process you're debugging is not built in Debug, make sure to build as debugging before debugging the process.

## How do I get IntelliSense to work correctly?

Make sure that you have a project or solution open. If you have multiple solutions, the extension will automatically open one or prompt you to open one. Next, search for "Trace" in the Settings search bar, and set the Dotnet > Server: to Trace from the drop-down. This option provides more output information to help the developer team diagnose the issue.

Set Dotnet Server to Trace

Once you've made this change, reload the window by opening the Command Palette (kb(workbench.action.showCommands)), then typing "Reload Window" and pressing kbstyle(Enter). After reloading the window, check the project log in the Output panel (kb(workbench.action.output.toggleOutput)) and selecting Projects from the drop-down. This will show any errors related to your project not being fully loaded. Copy all the text in the Output panel and report the issue through VS Code, making sure to include the copied text.

## C# extension fails to launch the server

As a workaround, you can point the .NET runtime acquisition extension to an existing .NET 7 install with the dotnetAcquisitionExtension.existingDotnetPath setting:

```json
{
    "dotnetAcquisitionExtension.existingDotnetPath": [
        {
            "extensionId": "msazuretools.azurerm-vscode-tools",
            "path": "C\\Program Files\\dotnet\\dotnet.exe"
        }
    ]
}

```
