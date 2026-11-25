---
title: "Frequently asked questions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/cpp/faq-cpp.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Frequently asked questions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-cpp-faq-cpp-2.md
---

# Frequently asked questions

> Source: https://code.visualstudio.com/docs/cpp/faq-cpp.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Frequently asked questions.

- How do I get IntelliSense to work correctly?
- What is the difference between includePath and browse.path in c_cpp_properties.json?
- Why do I see red squiggles under Standard Library types?
- How do I get the new IntelliSense to work with MinGW on Windows?
- How do I get the new IntelliSense to work with the Windows Subsystem for Linux?
- Why are my files corrupted on format?
- How do I recreate the IntelliSense database?
- What is the ipch folder?
- How do I disable the IntelliSense cache (ipch)?
- How do I set up debugging?
- How do I enable debug symbols?
- Why is debugging not working?
- What do I do if I suspect a C/C++ extension problem

## How do I get IntelliSense to work correctly?

Without any configuration, the extension will attempt to locate headers by searching your workspace folder and by emulating a compiler it finds on your computer. (for example, cl.exe/MinGW for Windows, gcc/clang for macOS/Linux). If this automatic configuration is insufficient, you can modify the defaults by running the C/C++: Edit Configurations (UI) command. In that view, you can change the compiler you want to emulate, the paths to include files you want to use, preprocessor definitions, and more.

Or, if you install a build system extension that interfaces with our extension, you can allow that extension to provide the configurations for you. For example, the CMake Tools extension can configure projects that use the CMake build system. Use the C/C++: Change Configuration Provider... command to enable any such extension to provide the configurations for IntelliSense.

A third option for projects without build system extension support is to use a [compile_commands.json](https://clang.llvm.org/docs/JSONCompilationDatabase.html) file if your build system supports generating this file. In the "Advanced" section of the Configuration UI, you can supply the path to your compile_commands.json and the extension will use the compilation information listed in that file to configure IntelliSense.

Note: If the extension is unable to resolve any of the #include directives in your source code, it will not show linting information for the body of the source file. If you check the Problems window in VS Code, the extension will provide more information about which files it was unable to locate. If you want to show the linting information anyway, you can change the value of the C_Cpp.errorSquiggles setting.
