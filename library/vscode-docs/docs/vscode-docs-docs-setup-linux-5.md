---
title: "Installing Visual Studio Code on Linux: Common questions (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/setup/linux.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Installing Visual Studio Code on Linux: Common questions (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-linux.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-linux-4.md
---

# Installing Visual Studio Code on Linux

> Source: https://code.visualstudio.com/docs/setup/linux.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installing Visual Studio Code on Linux: Common questions (cont. 2).

## Common questions (cont. 2)

```bash
sudo mkdir /etc/apt/sources.list.d
sudo touch /etc/apt/sources.list.d/vscode.list
```

</details>

<details>
<summary>Cannot move or resize the window while X forwarding a remote window</summary>

If using X forwarding to use VS Code remotely, use the native title bar to manipulate the window. Set setting(window.titleBarStyle) to native.

</details>

<details>
<summary>Repository changed its origin value</summary>

If an error similar to the following appears:

```plaintext
E: Repository '...' changed its 'Origin' value from '...' to '...'
N: This must be accepted explicitly before updates for this repository can be applied. See apt-secure(8) manpage for details.
```

Use apt instead of apt-get and accept the origin change when prompted:

```bash
sudo apt update
```

</details>
