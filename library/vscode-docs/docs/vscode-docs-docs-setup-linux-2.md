---
title: "Installing Visual Studio Code on Linux: Install VS Code on Linux (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/setup/linux.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Installing Visual Studio Code on Linux: Install VS Code on Linux (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-linux.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-setup-linux-3.md
---

# Installing Visual Studio Code on Linux

> Source: https://code.visualstudio.com/docs/setup/linux.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installing Visual Studio Code on Linux: Install VS Code on Linux (cont. 1).

## Install VS Code on Linux (cont. 1)

<details id="_rhel-fedora-and-centosbased-distributions">
<summary id="rhel-fedora-and-centos-based-distributions">RHEL, Fedora, and CentOS-based distributions</summary>

Microsoft provides the stable 64-bit VS Code package for RHEL, Fedora, and CentOS-based distributions in a yum repository.

1. Install the key and yum repository:

    ```bash
    sudo rpm --import https://packages.microsoft.com/keys/microsoft.asc &&
    echo -e "[code]\nname=Visual Studio Code\nbaseurl=https://packages.microsoft.com/yumrepos/vscode\nenabled=1\nautorefresh=1\ntype=rpm-md\ngpgcheck=1\ngpgkey=https://packages.microsoft.com/keys/microsoft.asc" | sudo tee /etc/yum.repos.d/vscode.repo > /dev/null
    ```

1. Update the package cache and install the package with dnf on Fedora 22 and later:

    ```bash
    sudo dnf install --refresh code # or code-insiders
    ```

    On older versions, use yum:

    ```bash
    yum check-update
    sudo yum install code # or code-insiders
    ```

> [!NOTE]
> Due to the manual signing process and publishing system, the yum repository could lag behind by up to three hours and not immediately contain the latest version of VS Code.

</details>

<details id="_snap-package">
<summary id="snap-package">Snap package</summary>

VS Code is officially distributed as a Snap package in the [Snap Store](https://snapcraft.io/store).

Get it from the Snap Store

Install the Snap package with this command:

```bash
sudo snap install --classic code # or code-insiders
```

Once installed, the Snap daemon automatically updates VS Code in the background. VS Code shows an in-product update notification whenever a new update is available.

> [!NOTE]
> If snap isn't available in your Linux distribution, check the [Installing snapd guide](https://docs.snapcraft.io/installing-snapd).

Learn more about snaps from the [official Snap documentation](https://docs.snapcraft.io).

</details>

## Install VS Code on Linux (cont. 2)

<details id="_opensuse-and-slebased-distributions">
<summary id="opensuse-and-sle-based-distributions">openSUSE and SLE-based distributions</summary>

The yum repository from the RHEL, Fedora, and CentOS panel also works for openSUSE and SLE-based systems.

1. Install the key and yum repository:

    ```bash
    sudo rpm --import https://packages.microsoft.com/keys/microsoft.asc &&
    echo -e "[code]\nname=Visual Studio Code\nbaseurl=https://packages.microsoft.com/yumrepos/vscode\nenabled=1\nautorefresh=1\ntype=rpm-md\ngpgcheck=1\ngpgkey=https://packages.microsoft.com/keys/microsoft.asc" | sudo tee /etc/zypp/repos.d/vscode.repo > /dev/null
    ```

1. Update the package cache and install the package:

    ```bash
    sudo zypper install code
    ```

</details>

<details id="_arch-linux-aur-package">
<summary id="arch-linux-aur-package">Arch Linux AUR package</summary>

The [Arch User Repository package for VS Code](https://aur.archlinux.org/packages/visual-studio-code-bin) is community maintained.

For installation details, see the Arch Linux wiki article about [installing AUR packages](https://wiki.archlinux.org/index.php/Arch_User_Repository).

</details>

<details id="_nix-package">
<summary id="nix-package">Nix package</summary>

The [VS Code Nix package](https://github.com/NixOS/nixpkgs/blob/master/pkgs/applications/editors/vscode/vscode.nix) in the nixpkgs repository is community maintained.

To install VS Code by using Nix:

1. Set the allowUnfree option to true in your config.nix.

1. Run this command:

    ```bash
    nix-env -i vscode
    ```

</details>

<details id="_manual-rpm-package">
<summary id="manual-rpm-package">Manual RPM package</summary>

Download and install the [VS Code .rpm package](https://go.microsoft.com/fwlink/?LinkID=760867) manually when repository installation is not available. Auto-update does not work unless the repository is installed.

## Install VS Code on Linux (cont. 3)

Install the downloaded .rpm package with your package manager, for example with dnf:

```bash
sudo dnf install <file>.rpm
```

> [!NOTE]
> Other binaries are available on the [VS Code download page](https://code.visualstudio.com/download).

</details>
