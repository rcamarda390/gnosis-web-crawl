---
title: "Remote Development with Linux: Remote host / container / WSL Linux prerequisites"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/linux.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Remote Development with Linux: Remote host / container / WSL Linux prerequisites."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-linux.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-linux-3.md
---

# Remote Development with Linux

> Source: https://code.visualstudio.com/docs/remote/linux.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Remote Development with Linux: Remote host / container / WSL Linux prerequisites.

## Remote host / container / WSL Linux prerequisites

Platform prerequisites are primarily driven by the version of the Node.js runtime (and by extension the [V8 JavaScript engine](https://v8docs.nodesource.com)) shipped in the server component automatically installed on each remote endpoint. This server also has a set of related native node modules that need to be compiled and tested for each target. 64-bit x86 glibc-based Linux distributions currently provide the best support given these requirements.

You may encounter issues with certain extensions with native dependencies with ARMv7l (AArch32) / ARMv8l (AArch64) glibc-based hosts, containers, or WSL and 64-bit x86 musl-based Alpine Linux. For ARMv7l/ARMv8l, extensions may only include x86_64 versions of native modules or runtimes in the extension. For Alpine Linux, included native code or runtimes may not work due to [fundamental differences](https://wiki.musl-libc.org/functional-differences-from-glibc.html) between how libc is implemented in Alpine Linux (musl) and other distributions (glibc). In both these cases, extensions will need to opt in to supporting these platforms by compiling / including binaries for these additional targets. Please raise an issue with the appropriate extension author requesting support if you encounter an extension that does not work as expected.

## Remote host / container / WSL Linux prerequisites (cont. 1)

| Distribution | Base Requirements | Remote - SSH Requirements | Notes |
|--------------|-------------------|------------------|-------|
| General |  kernel >= 4.18, glibc >=2.28, libstdc++ >= 3.4.25, tar | OpenSSH server, bash, and curl or wget | Run ldd --version to check the glibc version. Run strings /usr/lib64/libstdc++.so.6 \| grep GLIBCXX to see if libstdc++ 3.4.25 is available. |
| General for Arm32 | libatomic1 | No additional requirements. | |
| Ubuntu 20.04+, Debian 10+, Raspberry Pi OS Buster/10+ and downstream distributions | libc6 libstdc++6 ca-certificates tar | openssh-server bash and curl or wget | Requires kernel >= 4.18, glibc >= 2.28, libstdc++ >= 3.4.25. |
| RHEL / CentOS 8+ | glibc libgcc libstdc++ ca-certificates tar | openssh-server bash and curl or wget |   Requires kernel >= 4.18, glibc >= 2.28, libstdc++ >= 3.4.25. |
| Alpine Linux 3.16+ | musl libgcc libstdc++. musl >= 1.2.3, glibc not required. | Not yet supported. | Supported in Dev Containers and WSL. Extensions installed in the container may not work due to glibc dependencies in extension native code. |
| openSUSE Leap / SUSE Linux Enterprise 15+|glibc libgcc_s1 libstdc++6 ca-certificates gzip tar|curl or wget |Requires kernel >= 4.18, glibc, libstdc++6|

## Tips by Linux distribution

The following is a list of distributions and any base requirements that may be missing. End-of-life versions of distributions are not included.

* ✅ = Working
* ⚠️ = Working, but see note for limitations
* 🔬 = Experimental
* 🛑 = Unsupported, but has workaround
* ❌ = Unsupported
