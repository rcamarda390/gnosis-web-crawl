---
title: "Rust in Visual Studio Code: Common questions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/languages/rust.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Rust in Visual Studio Code: Common questions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-rust.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-languages-rust-4.md
---

# Rust in Visual Studio Code

> Source: https://code.visualstudio.com/docs/languages/rust.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Rust in Visual Studio Code: Common questions.

## Common questions

### Linker errors

If you see linker errors such as "error: linker link.exe not found" when you try to build your Rust program, you may be missing the necessary C/C++ toolset. Depending on your platform, you will need to install a toolset with a C/C++ linker to combine the Rust compiler output.

Windows

On Windows, you will need to also install [Microsoft C++ Build Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/) in order to get the C/C++ linker link.exe. Be sure to select the Desktop Development with C++ when running the Visual Studio installer.

> [!NOTE]
> You can use the C++ toolset from Visual Studio Build Tools along with Visual Studio Code to compile, build, and verify any codebase as long as you also have a valid Visual Studio license (either Community, Pro, or Enterprise).

macOS

You may need to install the XCode toolset by running xcode-select --install in a terminal.

Linux

You may need to install the GCC toolset via the build-essential package by running sudo apt-get install build-essential in a terminal.

For further troubleshooting advice, refer to the [Rust installation](https://doc.rust-lang.org/book/ch01-01-installation.html) guide.
