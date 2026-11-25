---
title: "Frequently asked questions: What is the difference between includePath and browse.path?"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/cpp/faq-cpp.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Frequently asked questions: What is the difference between includePath and browse.path?."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-faq-cpp.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-faq-cpp-3.md
---

# Frequently asked questions

> Source: https://code.visualstudio.com/docs/cpp/faq-cpp.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Frequently asked questions: What is the difference between includePath and browse.path?.

## What is the difference between includePath and browse.path?

These two settings are available in c_cpp_properties.json and can be confusing.

### includePath

This array of path strings is used by the "Default" IntelliSense engine, which provides semantic-aware IntelliSense features. The include paths are the same paths that you would send to your compiler via the -I switch. When your source files are parsed, the IntelliSense engine will prepend these paths to the files specified by your #include directives while attempting to resolve them. These paths are not searched recursively unless they end with /**.

### browse.path

This array of path strings is used by the "Tag Parser" ("browse engine"), which populates a database with global symbol information. This engine will recursively enumerate all files under the paths specified and track them as potential includes while tag parsing your project folder. To disable recursive enumeration of a path, you can append a /* to the path string.

When you open a workspace for the first time, the extension adds ${workspaceFolder}/ to the includePath and the browse.path is left undefined (so it defaults to the includePath). If this is undesirable, you can open your c_cpp_properties.json** file and change it.

## Why do I see red squiggles under Standard Library types?

The most common reason for this is missing include paths and defines. The easiest way to fix this is to set compilerPath in c_cpp_properties.json to the path to your compiler.

## How do I get the new IntelliSense to work with MinGW on Windows?

See [Get Started with C++ and Mingw-w64 in Visual Studio Code](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-mingw.md).

## How do I get the new IntelliSense to work with the Windows Subsystem for Linux?

See [Get Started with C++ and Windows Subsystem for Linux in Visual Studio Code](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-config-wsl.md).

## Why are my files corrupted on format?

Files can be corrupted (and other features can fail) if a workspace folder is opened via a path with symlinks (issue [vscode-cpptools#5061](https://github.com/microsoft/vscode-cpptools/issues/5061)). The workaround is to open the workspace folder using a path that has the symlinks resolved to their target.

## How do I recreate the IntelliSense database?

Starting in version 0.12.3 of the extension, there is a command to reset your IntelliSense database. Open the Command Palette (kb(workbench.action.showCommands)) and choose the C/C++: Reset IntelliSense Database command.

## What is the ipch folder?

The language server caches information about included header files to improve the performance of IntelliSense. When you edit C/C++ files in your workspace folder, the language server will store cache files in the ipch folder. By default, the ipch folder is stored under the user directory. Specifically, it is stored under %LocalAppData%/Microsoft/vscode-cpptools on Windows, $XDG_CACHE_HOME/vscode-cpptools/ on Linux (or $HOME/.cache/vscode-cpptools/ if XDG_CACHE_HOME is not defined), and $HOME/Library/Caches/vscode-cpptools/ on macOS. By using the user directory as the default path, it will create one cache location per user for the extension. As the cache size limit is applied to a cache location, having one cache location per user will limit the disk space usage of the cache to that one folder for everyone using the default setting value.

VS Code per-workspace storage folders were not used because the location provided by VS Code is not well known and we didn't want to write GB's of files where users may not see them or know where to find them.

With this in mind, we knew that we would not be able to meet the needs of every different development environment, so we provided settings to allow you to customize the way that works best for your situation.

## "C_Cpp.intelliSenseCachePath": <string>

This setting allows you to set workspace or global overrides for the cache path. For example, if you want to share a single cache location for all workspace folders, open the VS Code settings, and add a User setting for IntelliSense Cache Path.
