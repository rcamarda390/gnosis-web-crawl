---
title: "Sandbox Copilot agent sessions: Install missing sandbox dependencies"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agent-sandboxing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Sandbox Copilot agent sessions: Install missing sandbox dependencies."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing-8.md
---

# Sandbox Copilot agent sessions

> Source: https://code.visualstudio.com/docs/agents/run/agent-sandboxing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Sandbox Copilot agent sessions: Install missing sandbox dependencies.

## Install missing sandbox dependencies

Install packages and OS updates on the machine running the agent, not necessarily the computer displaying chat. For WSL, install inside the relevant Linux distribution. For a remote machine, Dev Container, or Codespace, install in that environment.

{% tabs id="sandbox-dependencies" %}
{% tab label="Linux and WSL2" %}

On Debian and Ubuntu, update the package index:

```bash
sudo apt-get update
```

After the update succeeds, install the packages:

```bash
sudo apt-get install bubblewrap slirp4netns util-linux iptables
```

On Fedora:

```bash
sudo dnf install bubblewrap slirp4netns util-linux iptables-nft
```

On Arch Linux, the following command also upgrades the system. Review the changes before approving:

```bash
sudo pacman -Syu bubblewrap slirp4netns util-linux iptables
```

On other glibc-based distributions, use the package manager or ask your administrator for:

* bwrap 0.5.0 or later and slirp4netns.
* unshare and nsenter from util-linux 2.35 or later. unshare must support --map-current-user and --keep-caps.
* All four firewall commands: iptables, ip6tables, iptables-restore, and ip6tables-restore, with a compatible firewall backend.

The environment also needs unprivileged user and network namespaces and read and write access to /dev/net/tun. If these are blocked, ask your administrator or container owner to adjust the environment. Installing packages doesn't make musl-based distributions such as Alpine Linux supported.

{% /tab %}
{% tab label="macOS" %}

No additional sandbox packages are needed. Open System Settings > General > Software Update and install applicable updates. Check the minimum OS version.

{% /tab %}
{% tab label="Windows" %}

There is no standalone sandbox package. Open Settings > Windows Update > Check for updates, install applicable updates, and restart when prompted. Check the supported update baselines.

{% /tab %}
{% /tabs %}

## Check Windows sandbox proxy access

If a sandboxed command can't reach the local proxy, open the [Settings editor](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) and find setting(chat.agent.sandbox.network.allowLocalNetwork). Turn it on only if you accept the additional access to the execution machine and private network.

This requirement applies when using a proxy, domain restrictions, or credential masking. If your organization manages the setting, contact your administrator. See network access for the security implications.
