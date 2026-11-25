---
title: "NuGet in Visual Studio Code"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/csharp/package-management.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use NuGet in Visual Studio Code."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-package-management-2.md
---

# NuGet in Visual Studio Code

> Source: https://code.visualstudio.com/docs/csharp/package-management.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use NuGet in Visual Studio Code.

NuGet is the package manager for .NET. It defines how packages for .NET are created, hosted, and consumed, while providing the tools for each of those functions. NuGet also manages the dependency tree on behalf of a project, so you only need to focus on the packages that you're directly using in a project.

In Visual Studio Code, you can manage your NuGet packages either directly from the C# Dev Kit Solution explorer, or by using the Command Palette.

* NuGet Commands in C# Dev Kit
* Dependency Management

To learn more about NuGet, go to the [NuGet documentation](https://learn.microsoft.com/nuget/what-is-nuget).

## NuGet commands in C# Dev Kit

In C# Dev Kit, you can perform NuGet package operations in one of two ways:

* Using the Command Palette (kb(workbench.action.showCommands))

* Right-clicking in the C# Dev Kit Solution explorer

The following sections describe how to use each NuGet command, using both of these two methods.

## Add a package

1. To add a NuGet package to your project, use the command NuGet: Add NuGet Package in the Command Palette (kb(workbench.action.showCommands)).

Screenshot showing command 'NuGet: Add NuGet Package' in the command palette 

2. If you have more than one project in your solution, you are asked to select which project you want to add the package to.

Screenshot showing quickpick menu with dropdown options "Project" and "Project2"

3. Next, enter a search term to search for NuGet packages by name.

Screenshot showing command palette search bar with placeholder text that reads "Enter a search term to search for a NuGet package."

    The Quick Pick shows a list of example NuGet packages to choose from.

Screenshot showing quickpicks dropdown menu with placeholder text that reads: "Select a NuGet package". The quickpick options show a list of example NuGet packages to choose from.

4. Next, select the version you want to apply.

Screenshot showing quickpicks dropdown menu with placeholder text that reads: "Select a NuGet package version". The quickpick options show a list of example NuGet package versions to choose from.

5. After you select a package and version number, C# Dev Kit adds it to your project and updates your project file and references.

## Update a package

1. To update a NuGet package in your project, use the command NuGet: Update NuGet Package in the Command Palette (kb(workbench.action.showCommands)).

2. If you have more than one project in your solution, you are asked to select which project contains the package that you would like to update.

3. Next, choose which package to update from the list of packages that are currently installed in your project and that have an update available. If no packages in your solution have an update available, you see a message notifying you of this.

4. Finally, you can select which version you would like to update the package to from a dropdown list of available versions.

Screenshot showing quickpicks dropdown menu with placeholder text that reads: "Select a NuGet package version". The quickpick options show a list of example NuGet packages to choose from. There are indicators on the list to show which version is currently installed in the users project ("current"), and which is the latest available version ("latest")

5. C# Dev Kit then performs the necessary changes and updates your project file and references.

## Remove a package

1. To remove a NuGet package from your project, use the command NuGet: Remove NuGet Package in the Command Palette (kb(workbench.action.showCommands)).

2. If you have more than one project in your solution, you are asked to select which project that you would like to remove a package from.

3. Next, choose which package you want to remove from the list of packages that are currently installed in your project.

4. C# Dev Kit then performs the necessary changes and updates your project file and references.
