---
title: "C++ extension settings reference: Configuration properties (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/cpp/customize-cpp-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use C++ extension settings reference: Configuration properties (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-customize-cpp-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-customize-cpp-settings-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-customize-cpp-settings-4.md
---

# C++ extension settings reference

> Source: https://code.visualstudio.com/docs/cpp/customize-cpp-settings.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use C++ extension settings reference: Configuration properties (cont. 2).

## Configuration properties (cont. 2)

- mergeConfigurations:
  Set to true to merge include paths, defines, and forced includes with those from a configuration provider.

- windowsSdkVersion:
  The version of the Windows SDK include path to use on Windows, for example 10.0.17134.0.

- macFrameworkPath:
  A list of paths for the IntelliSense engine to use while searching for included headers from Mac frameworks.

- forcedInclude:
  A list of files that should be included before any text in the source file is processed. Files are included in the order listed.

- compileCommands:
  An array of paths that contain the full path to the compile_commands.json file for the workspace. If there is a matching entry in compile_commands.json for a file open in the editor, that command line is used to configure IntelliSense for that file, instead of the other fields of c_cpp_properties.json.
  For more information about the file format, see the [Clang documentation](https://clang.llvm.org/docs/JSONCompilationDatabase.html). Some build systems, such as CMake, [simplify generating this file](https://cmake.org/cmake/help/v3.5/variable/CMAKE_EXPORT_COMPILE_COMMANDS.html).

- dotConfig:
  A path to a .config file, created by the Kconfig system. The Kconfig system generates a file with all the defines needed to build a project. Examples of projects that use the Kconfig system are the Linux Kernel and NuttX RTOS.

- customConfigurationVariables:
  Custom variables that can be queried through the command ${cpptools:activeConfigCustomVariable} to use for the input variables in launch.json or tasks.json.

- browse:
  The set of properties used in conjunction with IntelliSense to identify all symbols in your code base. These properties are used by features such as Go to Definition/Declaration, global symbol search, or when the "default" IntelliSense engine is unable to resolve the #includes in your source files.

## Configuration properties (cont. 3)

- recursiveIncludes:
  A set of properties used to configure how the extension processes an includePath entry that specifies a recursive search.

## Browse properties

- path:
  A list of paths whose source files are parsed to be used in global symbol searches. If omitted, includePath is used as the path. Searching on these paths is recursive by default. Specify * to indicate nonrecursive search. For example, ${workspaceFolder} searches through all subdirectories while ${workspaceFolder}/* does not.

- limitSymbolsToIncludedHeaders:
  When true, the Tag Parser only parses header files that are directly or indirectly included by a source file in ${workspaceFolder}. When false, the Tag Parser parses all code files found in the paths specified in the browse.path list.

- databaseFilename:
  The path to the generated symbol database. This property instructs the extension to save the workspace symbol database somewhere other than the workspace's default storage location. If a relative path is specified, it is made relative to the workspace's default storage location, not the workspace folder itself. The ${workspaceFolder} variable can be used to specify a path relative to the workspace folder (for example ${workspaceFolder}/.vscode/browse.vc.db)
