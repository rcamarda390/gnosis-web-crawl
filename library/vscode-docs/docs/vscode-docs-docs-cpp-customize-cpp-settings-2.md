---
title: "C++ extension settings reference: Configuration properties"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/cpp/customize-cpp-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use C++ extension settings reference: Configuration properties."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-customize-cpp-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-customize-cpp-settings-3.md
---

# C++ extension settings reference

> Source: https://code.visualstudio.com/docs/cpp/customize-cpp-settings.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use C++ extension settings reference: Configuration properties.

## Configuration properties

- name:
  A user-friendly name that identifies a configuration. Linux, Mac, and Win32 are special identifiers for configurations that are autoselected on those platforms. The Status Bar in VS Code shows you which configuration is active. You can also select the label in the Status Bar to change the active configuration.

- compilerPath:
  The full path to the compiler you use to build your project, for example /usr/bin/gcc, to enable more accurate IntelliSense. The extension queries the compiler to determine the system include paths and default defines to use for IntelliSense.

  Putting "compilerPath": "" (empty string) skips querying a compiler. This is useful if your preferred compiler doesn't support the arguments that are used for the query, as the extension defaults to any supported compilers it can find (like MSVC). Leaving out the compilerPath property does not skip the query.

- compilerArgs:
  Compiler arguments to modify the includes paths or defines used, for example -nostdinc++, -m32, etc. Arguments that take additional space-delimited arguments should be entered as separate arguments in the array, for example, for --sysroot <arg> use \"--sysroot\", \"<arg>\".

- intelliSenseMode:
  The IntelliSense mode to use that maps to an architecture-specific variant of MSVC, gcc, or Clang. If not set or if set to ${default}, the extension chooses the default for that platform.

  Platform defaults:
  - Windows: windows-msvc-x64
  - Linux: linux-gcc-x64
  - macOS: macos-clang-x64

  IntelliSense modes that only specify <compiler>-<architecture> variants (for example, gcc-x64) are legacy modes and are automatically converted to the <platform>-<compiler>-<architecture> variants based on the host platform.

## Configuration properties (cont. 1)

- includePath:
  An include path is a directory of header files that are included by a source file. For example, a source file contains the include directive #include "myHeaderFile.h", adding the path of this header file to the includePath. Specify a list of paths for the IntelliSense engine to use while searching for included header files. Searching on these paths is not recursive. Specify / at the end of the path to indicate recursive search. For example, ${workspaceFolder}/ searches through all subdirectories while ${workspaceFolder} will not. If you are on Windows with Visual Studio installed, or if a compiler is specified in the compilerPath setting, the system include paths should not be listed here.

- defines:
  A list of preprocessor definitions for the IntelliSense engine to use while parsing files. Optionally, use = to set a value, for example VERSION=1.

- cStandard:
  The version of the C language standard to use for IntelliSense. For example, c17, gnu23, or ${default}. Note: GNU standards are only used to query the set compiler to get GNU defines, and IntelliSense emulates the equivalent C standard version.

- cppStandard:
  The version of the C++ language standard to use for IntelliSense. For example, c++20, gnu++23, or ${default}. Note: GNU standards are only used to query the set compiler to get GNU defines, and IntelliSense emulates the equivalent C++ standard version.

- configurationProvider:
  The ID of a VS Code extension that can provide IntelliSense configuration information for source files. For example, use the VS Code extension ID ms-vscode.cmake-tools to provide configuration information from the CMake Tools extension. If you specified a configurationProvider, the configuration it provides takes precedence over your other settings in c_cpp_properties.json.

  A configurationProvider candidate extension must implement [vscode-cpptools-api](https://github.com/microsoft/vscode-cpptools-api).
