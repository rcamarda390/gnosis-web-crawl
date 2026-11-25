---
title: "Install Tailscale on Linux"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/install/linux.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Install Tailscale on Linux."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-install-linux-2.md
---

# Install Tailscale on Linux

> Source: https://tailscale.com/docs/install/linux.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Install Tailscale on Linux.

Last validated Jan 5, 2026

You can install the Tailscale client on a variety of Linux distributions using either our automated install script or distribution-specific package managers. This topic covers both mainstream distributions and those with alternative package management systems.

## Mainstream distributions

If you're installing the client on a distribution of Linux that contains a package manager such as apt, yum, or zypper, run the following command:

```bash
curl -fsSL https://tailscale.com/install.sh | sh
```

> Tip:
>
> This is the same script available on our [Download][co-download] page. If you prefer not to use curl | sh, visit the [Tailscale Packages - stable track][pk-stable] page for manual installation instructions for your distribution.

After installation completes, start the Tailscale client:

```bash
sudo tailscale up
```

The output will display a URL that you can use to authenticate to your Tailscale network (known as a tailnet). After you authenticate, check the [Machines](https://console.tailscale.com/admin/machines) page of the admin console to confirm the device appears in your tailnet.

This method works on the following distributions:

* Ubuntu-based distributions
* Debian-based distributions
* Red Hat Enterprise Linux (RHEL), CentOS, Fedora, and derivatives
* Raspberry Pi OS
* Amazon Linux
* openSUSE and SUSE Linux Enterprise
* Oracle Linux
* VMware Photon OS

For detailed list of version-specific instructions for supported platforms, refer to the [Tailscale Packages - stable track][pk-stable] page.

If there is a distribution that you would like us to officially support, contact [Tailscale Support][co-support] so that we can consider adding official support for the distribution.

## Other distributions

You can install the Tailscale client on distributions with alternative package managers.

* [Arch Linux][xt-install-arch]
* [NixOS][xt-install-nixos]

## Static binaries

For other Linux distributions not covered by the install script, we provide static binaries as an alternative.

To install a static binary version of the Tailscale client:

1. [Download][pk-stable-binaries] the static binaries for your CPU architecture.

2. Unpack the archive:

   ```shell
   tar xvf tailscale_<version>_<architecture>.tgz
   ```

   For example, if you've downloaded version 1.90.6 of the Tailscale client for AMD64, the command is tar xvf tailscale_1.90.6_amd64.tgz.

3. Start [tailscaled daemon][docs-tailscaled]:

   ```shell
   sudo tailscaled --state=tailscaled.state
   ```

   If you want to configure systemd to run tailscaled automatically, a service configuration is available in the systemd/ subdirectory of the unpacked archive.

4. Start the Tailscale client:

   ```shell
   sudo tailscale up
   ```

The output will display a URL that you can use to authenticate to your tailnet. After you authenticate, check the [Machines](https://console.tailscale.com/admin/machines) page of the admin console to confirm the device appears in your tailnet.

## Verify the installation

When you add a machine to a tailnet, it's assigned a Tailscale IPv4 and IPv6 address. This helps other machines, nodes, and devices know how to reach it over the secure tailnet.

To display the Tailscale IPv4 and IPv6 addresses for your device, run:

```shell
tailscale ip
```

Check the connection status:

```bash
tailscale status
```
