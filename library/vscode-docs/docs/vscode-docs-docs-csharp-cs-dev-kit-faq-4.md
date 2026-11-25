---
title: "C# Dev Kit FAQ: The Solution Explorer displays \"A compatible .NET SDK was not found\""
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use C# Dev Kit FAQ: The Solution Explorer displays \"A compatible .NET SDK was not found\"."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-cs-dev-kit-faq.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-cs-dev-kit-faq-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-cs-dev-kit-faq-5.md
---

# C# Dev Kit FAQ

> Source: https://code.visualstudio.com/docs/csharp/cs-dev-kit-faq.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use C# Dev Kit FAQ: The Solution Explorer displays "A compatible .NET SDK was not found".

## The Solution Explorer displays "A compatible .NET SDK was not found"

The most likely cause of this error is a global.json file that specifies a different SDK than what is installed on the system.

A compatible .NET SDK was not found

Open the Output window and switch to the Projects pane to look for more information. You should see something like this:

Output Window Projects Pane

To fix the issue, either update the global.json to specify an installed SDK or install the specified SDK from the [Download .NET](https://aka.ms/dotnet/download) page.

Next, close and reopen the workspace.

It is also possible that the SDK is not installed in a location known to C# Dev Kit. This can happen, for example, if the SDK was installed by a package manager rather than through the Microsoft-provided installers. To fix this, uninstall the SDK via the package manager, and then install it via [Download .NET](https://aka.ms/dotnet/download).

## Why don't my tests appear in the Test Explorer panel?

Make sure your solution includes a test project. Only test projects that are part of the opened solution will be included. To see if the test project is part of the solution, open the Solution Explorer view in the File Explorer and see if the project appears in the tree. Right-click on the solution node to add existing test projects, or to create a new test project in the solution.

C# Dev Kit also requires that it has built your project successfully before tests appear in the Test Explorer panel. Also, if a Clean is done on your project/solution, the test dlls are removed from the Test Explorer panel.

Once you have validated that your test project is part of the solution, build your solution by right-clicking on the solution in the Solution Explorer and select Build or use kb(workbench.action.tasks.build). Once the build has been completed, your tests will appear in the Test Explorer panel.

## Why don't my tests appear in the Test Explorer panel? (cont. 1)

If your tests are still not appearing, consider the following additional checks:
- Supported .NET Core SDK: Ensure you are using a supported .NET Core SDK for your platform and machine. Some SDKs do not work on specific operating systems or architectures. For more information, check the official .NET download page: [https://dotnet.microsoft.com/en-us/download](https://dotnet.microsoft.com/en-us/download).
- Valid SDK installation: Verify that a valid SDK installation is detected. You can enable diagnostic logging to check which SDK is detected for your .NET project. Note that .NET SDKs installed via unsupported tools like ASDF or [Mise](https://mise.jdx.dev/) may not be detected, as they deviate from Microsoft’s official installation methods. We recommend following the [official instructions](https://dotnet.microsoft.com/en-us/download).
- Build output: Confirm that the build is complete and has generated the corresponding output binaries, such as .dll or .exe files.
- Project loading: Ensure all projects have finished loading. In the Solution Explorer, look for a test icon next to test projects to confirm they are detected.

## My tests appear in the Test Explorer panel, but I cannot debug them

Make sure that your tests are targeting NET Core. C# Dev Kit does not support .NET Framework projects, although .NET Framework projects may load and appear to work. The debugger in VS Code does not support .NET Framework.

## I just added new tests to my test project, and they are not appearing in the Test Explorer panel?

C# Dev Kit requires that it has built your project successfully before tests will appear in the Test Explorer panel.

Build your solution by right-clicking on the solution in the Solution Explorer and select Build or kb(workbench.action.tasks.build). Once the build has been completed, your tests will appear in the Test Explorer panel.
