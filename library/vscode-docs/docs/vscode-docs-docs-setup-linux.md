---
title: "Installing Visual Studio Code on Linux"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/setup/linux.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Installing Visual Studio Code on Linux."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-linux-2.md
---

# Installing Visual Studio Code on Linux

> Source: https://code.visualstudio.com/docs/setup/linux.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installing Visual Studio Code on Linux.

Visual Studio Code is available on Linux through official Debian, RPM, and Snap packages. Community-maintained packages are also available for Arch Linux and Nix.

For an organization-managed rollout, follow [Deploy to managed devices](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-deployment.md) to plan package distribution, policy delivery, and pilot validation.

## Install VS Code on Linux

Choose the package method that matches your Linux distribution.

<details id="_debian-and-ubuntubased-distributions">
<summary id="debian-and-ubuntu-based-distributions">Debian and Ubuntu-based distributions</summary>

1. Download the [.deb package](https://go.microsoft.com/fwlink/?LinkID=760868).

1. Install the package with the graphical software center, or install it from the command line:

    ```bash
    sudo apt install ./<file>.deb

    # On older Linux distributions, run these commands instead:
    # sudo dpkg -i <file>.deb
    # sudo apt-get install -f # Install dependencies
    ```

    > [!NOTE]
    > Other binaries are available on the [VS Code download page](https://code.visualstudio.com/download).

The .deb package prompts to install the apt repository and signing key, which enables auto-update through the system package manager.

For non-interactive installation, run this command before installing the .deb package to automatically install the apt repository and signing key:

```bash
echo "code code/add-microsoft-repo boolean true" | sudo debconf-set-selections
```

To manually install the apt repository:

1. Install the signing key:

    ```bash
    sudo apt install wget gpg &&
    wget -qO- https://packages.microsoft.com/keys/microsoft.asc | sudo gpg --dearmor -o /usr/share/keyrings/microsoft.gpg
    ```

1. Create a /etc/apt/sources.list.d/vscode.sources file with these contents:

    ```plaintext
    Types: deb
    URIs: https://packages.microsoft.com/repos/code
    Suites: stable
    Components: main
    Architectures: amd64,arm64,armhf
    Signed-By: /usr/share/keyrings/microsoft.gpg
    ```

1. Update the package cache and install the package:

    ```bash
    sudo apt update &&
    sudo apt install code # or code-insiders
    ```

> [!NOTE]
> Due to the manual signing process and publishing system, the Debian repository could lag behind by up to three hours and not immediately contain the latest version of VS Code.

</details>
