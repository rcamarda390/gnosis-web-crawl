---
title: "Remote Development FAQ: Can I run VS Code Server on older Linux distributions? (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/faq.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Remote Development FAQ: Can I run VS Code Server on older Linux distributions? (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-faq.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-faq-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-faq-5.md
---

# Remote Development FAQ

> Source: https://code.visualstudio.com/docs/remote/faq.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Remote Development FAQ: Can I run VS Code Server on older Linux distributions? (cont. 1).

## Can I run VS Code Server on older Linux distributions? (cont. 1)

    ```docker
    FROM ubuntu:latest

    RUN apt-get update
    RUN apt-get install -y gcc g++ gperf bison flex texinfo help2man make libncurses5-dev \
    python3-dev autoconf automake libtool libtool-bin gawk wget bzip2 xz-utils unzip \
    patch rsync meson ninja-build

    # Install crosstool-ng
    RUN wget http://crosstool-ng.org/download/crosstool-ng/crosstool-ng-1.26.0.tar.bz2
    RUN tar -xjf crosstool-ng-1.26.0.tar.bz2
    RUN cd crosstool-ng-1.26.0 && ./configure --prefix=/crosstool-ng-1.26.0/out && make && make install
    ENV PATH=$PATH:/crosstool-ng-1.26.0/out/bin
    ```

    Once you have an environment with [Crosstool-ng](https://crosstool-ng.github.io/docs/) and the relevant configs prepared, run the following commands to generate the sysroot

    ```sh
    mkdir toolchain-dir
    cd toolchain-dir
    cp <path-to-config-file> .config
    ct-ng build
    ```

2. VS Code server uses [patchelf](https://github.com/NixOS/patchelf) during the installation process to consume the required libraries from the sysroot.

> [!IMPORTANT]
> patchelf v0.17.x is known to cause segfaults with the remote server, we recommend using patchelf >=v0.18.x

3. Install the patchelf binary and the sysroot on the remote host

4. Create the following 3 environment variables:

    * VSCODE_SERVER_CUSTOM_GLIBC_LINKER path to the dynamic linker in the sysroot (used for --set-interpreter option with [patchelf](https://github.com/NixOS/patchelf))
    * VSCODE_SERVER_CUSTOM_GLIBC_PATH path to the library locations in the sysroot (used as --set-rpath option with [patchelf](https://github.com/NixOS/patchelf))
    * VSCODE_SERVER_PATCHELF_PATH path to the [patchelf](https://github.com/NixOS/patchelf) binary on the remote host

You can now connect to the remote by using the [Remote - SSH](https://aka.ms/vscode-remote/download/ssh) extension. On successful connection, VS Code will show a dialog and banner message about the connection not being supported.

## Can I run VS Code Server on 32-bit ARM Linux hosts?

VS Code release 1.122 is the last release that supports running the prebuilt servers on 32-bit ARM Linux hosts. Starting with VS Code release 1.123, you will need to use a supported x86_64 or ARM64 Linux host for remote development.

## Can I install individual extensions instead of the extension pack?

Yes. The [Remote Development extension pack](https://aka.ms/vscode-remote/download/extension) provides a convenient way for you to access all of the latest remote capabilities as they are released. However, you can always install the individual extensions from the Marketplace or VS Code Extensions view.

* [Remote - SSH](https://aka.ms/vscode-remote/download/ssh)
* [Dev Containers](https://aka.ms/vscode-remote/download/containers)
* [WSL](https://aka.ms/vscode-remote/download/wsl)

## How can I review and configure extension settings?

As with [other parts of Visual Studio Code](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md), you can customize each of the Remote Development extensions through their settings. Using Dev Containers as an example, you may review a list of all Dev Containers settings by opening the extension in the Extensions view (kb(workbench.view.extensions)), and navigating to Feature Contributions:

List of settings in Feature Contributions
