---
title: "Project management: Solution Folders"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/csharp/project-management.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Project management: Solution Folders."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-project-management.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-project-management-3.md
---

# Project management

> Source: https://code.visualstudio.com/docs/csharp/project-management.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Project management: Solution Folders.

## Solution Folders

In the Solution Explorer, if a solution contains Solution Folders (virtual folders used to group projects in a solution), they will be displayed. Here, you can interact with Solution Folder contents. To add a new Solution Folder, you can right-click the solution and select the New Solution Folder menu item. Take a look at the short video below.

C# Dev Kit new solution folder

In the video above, a new Solution Folder named "tests" was created. After creating a Solution Folder, you can add a project into it with the Add Existing Project context menu. The animation below shows this experience.

Add existing project

You can also add a new file to the Solution Folder with the Add New File context menu shown in the following image.

Add file to solution folder

After you invoke this command, you will be prompted to select the file template to be used in the Command Palette. The image below shows this.

Add new file from Command Palette 

This list shows the file templates that the extension currently supports for Solution Folders. To create a file without using a template (to create a blank file), select Custom file (without template).

To remove a Solution Folder, you can use the Remove context menu option.

Remove Solution Folder

When you remove a Solution Folder from a solution, the Solution Folder and its contents are removed from the solution. The files, and/or projects, that it contains are not deleted from disk. Now that we've discussed Solution Folders, let's move on to see how to interact more with projects in the Solution Explorer.

## Working with projects

In the Solution Explorer, there are a number of features to enable you to work with projects. When you first open a solution, you will see the projects and Solution Folders. You can expand Solution Folders or projects to see its contents. The image below shows the Solution Explorer with a few nodes expanded.

Solution Explorer with expanded nodes

In the image above, we can see the Solution Explorer with a couple Solution Folders expanded, as well as the TemplatesWeb project. There is minimal file nesting supported in this release, we will expand on that support to be more consistent with the file nesting that is seen in Visual Studio IDE.

From here, you can open files by double-clicking them in the Solution Explorer. You can also right-click items in the Solution Explorer to get a context-specific menu for available actions. For example, to add a new file to a project, right-click on the project and select Add New File. When you select that option, you'll be prompted to choose the file template to be used for the default content. You'll get the best experience here if you are working on a project targeting .NET 7.0.200 or above.

You can also add files into projects by creating files as you normally would in VS Code and save them under the folder containing the project file. By default, new files added to the project folder will automatically be added to the project.
