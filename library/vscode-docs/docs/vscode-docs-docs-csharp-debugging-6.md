---
title: "Debugging: Supported projects and scenarios"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/csharp/debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Debugging: Supported projects and scenarios."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-csharp-debugging-5.md
---

# Debugging

> Source: https://code.visualstudio.com/docs/csharp/debugging.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Debugging: Supported projects and scenarios.

## Supported projects and scenarios

C# Dev Kit supports the "classic" Hot Reload experience, also known as Edit and Continue. You can apply code changes while debugging regardless if you are stopped at a breakpoint or the program is running.

As of November 2023, some features such as MetadataUpdateHandler, which enables ASP.NET Core applications to automatically refresh the browser [after a change is made](https://learn.microsoft.com/dotnet/api/system.reflection.metadata.metadataupdatehandlerattribute?view=net-8.0), are not available yet. Applying code changes without debugging is also not supported.

The runtime added support for applying changes while debugging on Linux/macOS in .NET 8, so a runtime version of .NET 8+ is required when applying code changes for .NET apps running on these operating systems.

| Application Type | Supports Hot Reload with C# Dev Kit | .NET 8+ Required |
|------------------|-----------|-----------|
| Console | ✅ | Linux/macOS Only |
| Test Projects | ✅ | Linux/macOS Only |
| Class Library Projects | ✅ | Linux/macOS Only |
| ASP.NET Core | ⚠️* _Currently only supports changes on .cs files_ | Linux/macOS Only |
| MAUI | ❌* _Available soon_ | -- |
| Unity | ❌ | -- |

See [supported projects](by-subject/vscode-docs/docs/vscode-docs-docs-csharp-cs-dev-kit-faq.md) for more information on projects currently supported by C# Dev Kit. Also see the [C# Dev Kit FAQ](by-subject/vscode-docs/docs/vscode-docs-docs-csharp-cs-dev-kit-faq.md) for more information on troubleshooting other unsupported scenarios.

## How to apply code changes

Once a Hot Reload session starts and new changes are made, you can apply these changes to your application with any of the following actions:

| Action                                                 | Explanation                                                                                                                                                            |
|--------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Hot Reload <br> kbstyle(Ctrl+Shift+Enter) | Apply code changes, available from the Debug Toolbar. |
| Save File <br> kb(workbench.action.files.save)        | Start applying code changes if csharp.debug.hotReloadOnSave is set to true. See User settings for more information. |
| Continue / Step Over / Step Into / Step Out <br> kb(workbench.action.debug.continue) / kb(workbench.action.debug.stepOver) / kb(workbench.action.debug.stepInto) / kb(workbench.action.debug.stepOut)        | When changes were made while on a break state (for example, while stopped at a breakpoint), these commands will automatically apply them. |

Hot Reload demonstrated on ASP.NET

## Next steps

Read on to find out about:

* [Debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) - Find out how to use the debugger in VS Code with your project for any language.
