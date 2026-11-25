---
title: "Frequently asked questions: \"C_Cpp.intelliSenseCacheSize\": <number>"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/cpp/faq-cpp.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Frequently asked questions: \"C_Cpp.intelliSenseCacheSize\": <number>."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-faq-cpp.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-faq-cpp-2.md
---

# Frequently asked questions

> Source: https://code.visualstudio.com/docs/cpp/faq-cpp.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Frequently asked questions: "C_Cpp.intelliSenseCacheSize": <number>.

## "C_Cpp.intelliSenseCacheSize": <number>

This setting allows you to set a limit on the amount of caching the extension does. This is an approximation, but the extension will make a best effort to keep the cache size as close to the limit you set as possible. If you are sharing the cache location across workspaces as explained above, you can still increase/decrease the limit, but you should make sure that you add a User setting for IntelliSense Cache Size.

## How do I disable the IntelliSense cache (ipch)?

If you do not want to use the IntelliSense caching feature (such as to work around a bug that may only occur when the cache is enabled), you can disable the feature by setting the IntelliSense Cache Size setting to 0 (or "C_Cpp.intelliSenseCacheSize": 0" in the JSON settings editor). Disabling the cache may also be beneficial if you're seeing excessive disk writing, particularly when editing headers.

## How do I set up debugging?

The debugger needs to be configured to know which executable and debugger to use:

From the main menu, select Run > Add Configuration....

The file launch.json will now be open for editing with a new configuration. The default settings will *probably* work except that you need to specify the program setting.

See [Configure C/C++ debugging](by-subject/vscode-docs/docs/vscode-docs-docs-cpp-launch-json-reference.md) for more in-depth documentation on how to configure the debugger.

## How do I enable debug symbols?

Enabling debug symbols is dependent on the type of compiler you are using. Below are some of the compilers and the compiler options necessary to enable debug symbols.

When in doubt, please check your compiler's documentation for the options necessary to include debug symbols in the output. This may be some variant of -g or --debug.

### Clang (C++)

- If you invoke the compiler manually, add the --debug option.
- If you're using a script, make sure the CXXFLAGS environment variable is set. For example, export CXXFLAGS="${CXXFLAGS} --debug".
- If you're using CMake, make sure the CMAKE_CXX_FLAGS is set. For example, export CMAKE_CXX_FLAGS=${CXXFLAGS}.

### Clang (C)

See Clang C++ but use CFLAGS instead of CXXFLAGS.

### gcc or g++

If you invoke the compiler manually, add the -g option.

### cl.exe

Symbols are located in the *.pdb file.

## Why is debugging not working?

### My breakpoints aren't being hit

When you start debugging, if your breakpoints aren't bound (solid red circle) or they are not being hit, you may need to enable debug symbols during compilation.

### Debugging starts but all the lines in my stack trace are grey

If your debugger is showing a grey stack trace, won't stop at a breakpoint, or the symbols in the call stack are grey, then your executable was compiled without debug symbols.

## What do I do if I suspect a C/C++ extension problem

If you have any other questions, please start a discussion at [GitHub discussions](https://github.com/microsoft/vscode-cpptools/discussions), or if you find an issue that needs to be fixed, file an issue at [GitHub issues](https://github.com/microsoft/vscode-cpptools/issues).

If you are experiencing a problem with the extension that we can't diagnose based on information in your issue report, we might ask you to enable debug logging and send us your logs. See [C/C++ extension logging](https://code.visualstudio.com/docs/cpp/enable-logging-cpp.md) for how to get C/C++ extension logs.
