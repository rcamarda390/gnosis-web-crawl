---
title: "Remote Development with Linux: Tips by Linux distribution (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/linux.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Remote Development with Linux: Tips by Linux distribution (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-linux.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-linux-2.md
---

# Remote Development with Linux

> Source: https://code.visualstudio.com/docs/remote/linux.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Remote Development with Linux: Tips by Linux distribution (cont. 1).

## Tips by Linux distribution (cont. 1)

| Server Distribution | Docker Image | Missing libraries | Notes / additional steps |
|---------------------|--------------|-------------------|------------------|
| ⚠️ Alpine Linux 3.16 (64-bit) | alpine:3.16 | libgcc libstdc++ |  Supported in Dev Containers and WSL only. Some extensions installed in the container may not work due to glibc dependencies in extension native code. |
| ✅ CentOS 8 Server (64-bit) | centos:8 | &lt;none&gt; | &lt;none&gt; |
| ❌ CentOS 7 Server (64-bit) | centos:7 | glibc >= 2.28, libstdc++ >= 3.4.25 | &lt;none&gt; |
| ✅ Debian 10 Server (64-bit) | debian:10 | &lt;none&gt; | &lt;none&gt; |
| ❌ Debian 9 Server (64-bit) | debian:9 | glibc >= 2.28, libstdc++ >= 3.4.25 | &lt;none&gt; |
| ✅ openSUSE Leap Server 15 (64-bit) |   opensuse/leap:15 | Docker image is missing tar and gzip. |  &lt;none&gt; |
| ✅ Oracle Linux 8 (64-bit) | oraclelinux:8 | &lt;none&gt; | &lt;none&gt; |
| ❌ Oracle Linux 7 (64-bit) | oraclelinux:7 | glibc >= 2.28, libstdc++ >= 3.4.25. Docker image is missing tar. | &lt;none&gt; |
| ⚠️ Raspberry Pi OS Buster/10 (ARMv7l 32-bit) | &lt;n/a&gt; | &lt;none&gt; | Some extensions may not work when installed on an ARMv7l host due to extension x86 native code. Dev Containers does support connecting to containers on an ARM host. |
| ✅ RedHat Enterprise Linux 8 (64-bit) |  | &lt;none&gt; | &lt;none&gt; |
| ❌ RedHat Enterprise Linux 7 (64-bit) |  | glibc >= 2.28, libstdc++ >= 3.4.25 | &lt;none&gt; |
| ✅ SUSE Linux Enterprise Server 15 (64-bit) |  |  Docker image is missing tar and gzip. |  &lt;none&gt; |
| ✅ Ubuntu Server 20.04 (64-bit) | ubuntu:20.04 | &lt;none&gt;  | &lt;none&gt; |
| ❌ Ubuntu Server 18.04 (64-bit) | ubuntu:18.04 | glibc >= 2.28  | &lt;none&gt; |

## Questions or feedback

* See [Tips and Tricks](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md) or the [FAQ](by-subject/vscode-docs/docs/vscode-docs-docs-remote-faq.md).
* Search on [Stack Overflow](https://stackoverflow.com/questions/tagged/vscode-remote).
* Add a [feature request](https://aka.ms/vscode-remote/feature-requests) or [report a problem](https://aka.ms/vscode-remote/issues/new).
* Create a [Dev Container Template](https://containers.dev/templates) or [Feature](https://containers.dev/features) for others to use.
* Contribute to [our documentation](https://github.com/microsoft/vscode-docs) or [VS Code itself](https://github.com/microsoft/vscode).
* See our [CONTRIBUTING](https://aka.ms/vscode-remote/contributing) guide for details.
