---
title: "Installing Visual Studio Code on Linux: Common questions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/setup/linux.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Installing Visual Studio Code on Linux: Common questions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-linux.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-linux-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-linux-5.md
---

# Installing Visual Studio Code on Linux

> Source: https://code.visualstudio.com/docs/setup/linux.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installing Visual Studio Code on Linux: Common questions.

## Common questions

<details>
<summary>Package git is not installed</summary>

This error can appear during installation when the package manager's lists are out of date. Update the package manager and install again:

```bash
# For .deb
sudo apt-get update

# For .rpm on Fedora 21 and earlier
sudo yum check-update

# For .rpm on Fedora 22 and later
sudo dnf check-update
```

</details>

<details>
<summary>Conflicts with VS Code packages from other repositories</summary>

Some distributions, such as [Pop!_OS](https://pop.system76.com), provide their own code package. To ensure that the official VS Code repository is used, create a file named /etc/apt/preferences.d/code with this content:

```plaintext
Package: code
Pin: origin "packages.microsoft.com"
Pin-Priority: 9999
```

</details>

<details>
<summary>Debian and moving files to trash</summary>

If deleting files from the VS Code Explorer fails on Debian, the trash implementation used by VS Code might be missing.

Run this command to install the missing packages:

```bash
sudo apt-get install gvfs libglib2.0-bin
```

</details>

<details>
<summary>"Visual Studio Code is unable to watch for file changes in this large workspace" (error ENOSPC)</summary>

This notification indicates that the VS Code file watcher is running out of file handles. This often happens when opening a workspace that contains many files. Before adjusting platform limits, add large folders, such as Python .venv, to the setting(files.watcherExclude) setting. Other running applications might also consume file handles, so closing other applications might help.

View the current limit by running:

```bash
cat /proc/sys/fs/inotify/max_user_watches
```

Increase the limit to the maximum by editing /etc/sysctl.conf and adding this line to the end of the file. Arch Linux and Ubuntu 24.10 and later use files in /etc/sysctl.d/*.conf.

```bash
fs.inotify.max_user_watches=524288
```

Load the new value:

```bash
sudo sysctl --system
```

## Common questions (cont. 1)

Each file watch [takes up 1,080 bytes](https://stackoverflow.com/a/7091897/1156119). If all 524,288 watches are consumed, the upper bound is around 540 MiB. In memory-constrained environments, choose a lower value.

Another option is to exclude specific workspace directories from the VS Code file watcher with the setting(files.watcherExclude) [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md). The default setting(files.watcherExclude) value excludes node_modules and some folders under .git. Add other directories that VS Code should not track.

```json
"files.watcherExclude": {
    "**/.git/objects/**": true,
    "**/.git/subtree-cache/**": true,
    "**/node_modules/*/**": true
}
```

</details>

<details>
<summary>I can't see Chinese characters in Ubuntu</summary>

Open the application menu, then choose File > Preferences > Settings. In the Text Editor > Font section, set Font Family to Droid Sans Mono, Droid Sans Fallback.

To edit the settings.json file directly, set setting(editor.fontFamily):

```json
"editor.fontFamily": "Droid Sans Mono, Droid Sans Fallback"
```

</details>

<details>
<summary>The code bin command does not bring the window to the foreground on Ubuntu</summary>

Running code . on Ubuntu when VS Code is already open in the current directory does not bring VS Code into the foreground. This is an operating system behavior that can be changed with ccsm.

```bash
# Install
sudo apt-get update
sudo apt-get install compizconfig-settings-manager

# Run
ccsm
```

Under General > General Options > Focus & Raise Behavior, set Focus Prevention Level to Off. This operating system setting applies to all applications, not only VS Code.

</details>

<details>
<summary>Cannot install .deb package due to "/etc/apt/sources.list.d/vscode.list: No such file or directory"</summary>

This error can occur when sources.list.d doesn't exist or the current user doesn't have access to create the file. Create the folder and an empty vscode.list file:
