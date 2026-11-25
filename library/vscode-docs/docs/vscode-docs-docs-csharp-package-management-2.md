---
title: "NuGet in Visual Studio Code: Include prerelease package versions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/csharp/package-management.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use NuGet in Visual Studio Code: Include prerelease package versions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-package-management.md
---

# NuGet in Visual Studio Code

> Source: https://code.visualstudio.com/docs/csharp/package-management.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use NuGet in Visual Studio Code: Include prerelease package versions.

## Include prerelease package versions

If you are looking to update or add a prerelease version of a NuGet package, you first need to set the Include Prerelease Package Versions to true.

You can find this option under File > Preferences > Settings (kb(workbench.action.openSettings)) and searching for nuget.includePrereleasePackageVersions to true.

## Dependency management

### Automatic NuGet restore

For a .NET project, a package restore happens automatically when you create a project from a template, build, load, or make changes to an SDK-style project. You can view in the progress and logs in the Output panel.

Automatic NuGet package restore

For projects that use <PackageReference>, you can see the package references in the Solution Explorer section of Visual Studio Code.

Package references in the Solution Explorer

Packages that don't install properly when a restore happens or when you run a build, will show error icons in Solution Explorer.

Note: At this time, you cannot right-click on projects to manage your NuGet packages and there is not a NuGet Package Manager user interface in Visual Studio Code.

For more information on managing packages, see [Install and manage NuGet packages with the dotnet CLI](https://learn.microsoft.com/nuget/consume-packages/install-use-packages-dotnet-cli).
