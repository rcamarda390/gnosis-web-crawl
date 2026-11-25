---
title: "Testing with C# Dev Kit"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/csharp/testing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Testing with C# Dev Kit."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-testing-2.md
---

# Testing with C# Dev Kit

> Source: https://code.visualstudio.com/docs/csharp/testing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Testing with C# Dev Kit.

Testing in C# in Visual Studio Code is enabled by the C# Dev Kit extension. It's a lightweight extension to enhance your C# development experience.

## Overview

The extension supports the following test frameworks:

- [xUnit](https://learn.microsoft.com/dotnet/core/testing/unit-testing-with-dotnet-test)
- [NUnit](https://learn.microsoft.com/dotnet/core/testing/unit-testing-with-nunit)
- [MSTest](https://learn.microsoft.com/dotnet/core/testing/unit-testing-with-mstest)

The C# Dev Kit extension provides the following features:

- Run/Debug tests cases
- View test report
- View tests in Testing Explorer

## Requirements

- [.NET 6.0 SDK or later](https://dotnet.microsoft.com/download)
- Visual Studio Code (version 1.58.0 or later)
- [C# Dev Kit](https://marketplace.visualstudio.com/items?itemName=ms-dotnettools.csdevkit)

## Project setup

> Note: If you have already set up your C# test framework in your project, you can skip to the Features section.

## Enable testing and adding test framework packages to your project

You can enable a test framework for your project with just a few steps in the Solution Explorer:

xUnit

Open the Command Palette and select .NET:New Project.. then select xUnit Test Project and provide name and location for the new project. This will create a new project and directory that uses xUnit as the test library and configures the test runner by adding the following <PackageReference /> elements to the project file.

- Microsoft.NET.Test.Sdk
- xunit
- xunit.runner.visualstudio
- coverlet.collector

From the Terminal, run the following command:

```bash
dotnet add [location of your test csproj file] reference [location of the csproj file for project to be tested]
```

NUnit

Open the Command Palette and select .NET:New Project.. then select NUnit3 Test Project and provide name and location for the new project. This will create a new project and directory that uses NUnit as the test library and configures the test runner by adding the following <PackageReference /> elements to the project file.

- Microsoft.NET.Test.Sdk
- nunit
- NUnit3TestAdapter

From the Terminal, run the following command:
```bash
dotnet add [location of your test csproj file] reference [location of the csproj file for project to be tested]
```

MSTest

Open the Command Palette and select .NET:New Project.. then select MSTest Test Project and provide name and location for the new project. This will create a new project and directory that uses MSTest as the test library and configures the test runner by adding the following <PackageReference /> elements to the project file.

- Microsoft.NET.Test.Sdk
- MSTest.TestAdapter
- MSTest.TestFramework
- coverlet.collector

From the Terminal, run the following command:

```bash
dotnet add [location of your test csproj file] reference [location of the csproj file for project to be tested]
```

## Enable testing and adding test framework packages to your project (cont. 1)

Once your test project is configured, you can [add and review tests with AI](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-code-with-ai.md) using its existing xUnit, NUnit, or MSTest conventions. Provide the code under test and the expected behavior, then review the generated assertions and run the tests.

## Run/Debug test cases

Once you have written test cases, you will need to perform a build of your test project for them to be recognized as a test. Open the Command Palette and select .NET: Build. This will build your project.

[C# Dev Kit](https://marketplace.visualstudio.com/items?itemName=ms-dotnettools.csdevkit) will generate shortcuts (the green play button) on the left side of the class and method definition. To run the target test cases, select the green play button. You can also right-click on it to see more options.

## Test Explorer

The Test Explorer is a tree view to show all the test cases in your workspace. You can select the beaker button on the left-side Activity Bar of Visual Studio Code to open it. You can also run/debug your test cases and view their test results from there. If you have not performed a build of your project, select the Refresh Tests button to perform a build and discover all of your tests.
