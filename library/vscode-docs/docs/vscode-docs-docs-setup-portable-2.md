---
title: "Portable mode: Migrate to Portable mode"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/setup/portable.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Portable mode: Migrate to Portable mode."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-portable.md
---

# Portable mode

> Source: https://code.visualstudio.com/docs/setup/portable.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Portable mode: Migrate to Portable mode.

## Migrate to Portable mode

You can also migrate an existing installation to Portable mode.

### Windows, Linux

1. Download the [VS Code](https://code.visualstudio.com/download) (or [VS Code Insiders](https://code.visualstudio.com/insiders)) ZIP distribution for your platform.
2. Create the data folder as above.
3. Copy the user data directory Code to data and rename it to user-data:
    * Windows %APPDATA%\Code
    * Linux $HOME/.config/Code
4. Copy the extensions directory to data:
    * Windows %USERPROFILE%\.vscode\extensions
    * Linux ~/.vscode/extensions

As an example, here's the desired outcome on Windows:

```
|- VSCode-win32-x64-1.84.2
|   |- Code.exe (or code executable)
|   |- data
|   |   |- user-data
|   |   |   |- ...
|   |   |- extensions
|   |   |   |- ...
|   |- ...
```

### macOS

1. Download [VS Code](https://code.visualstudio.com/download) (or [VS Code Insiders](https://code.visualstudio.com/insiders)) for macOS.
2. Create the code-portable-data folder as above.
3. Copy the user data directory Code to code-portable-data and rename it to user-data:
    * $HOME/Library/Application Support/Code
4. Copy the extensions directory to code-portable-data:
    * ~/.vscode/extensions

## TMP directory

By default, the default TMP directory is still the system one even in Portable Mode, since no state is kept there. If you want to also have your TMP directory within your portable directory, you can create an empty tmp directory inside the data folder. As long as a tmp directory exists, it will be used for TMP data.
