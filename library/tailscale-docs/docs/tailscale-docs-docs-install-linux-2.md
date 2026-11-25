---
title: "Install Tailscale on Linux: Further exploration"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/install/linux.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Install Tailscale on Linux: Further exploration."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-install-linux.md
---

# Install Tailscale on Linux

> Source: https://tailscale.com/docs/install/linux.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Install Tailscale on Linux: Further exploration.

## Further exploration

### Disable key expiry

Devices in a tailnet periodically re-authenticate to stay secure through device key expiry, which requires re-authentication after a set period. For devices that should remain continuously connected, such as servers, Raspberry Pis, media centers, smart home hubs, Docker hosts, and NAS devices, you can disable key expiry to avoid any unnecessary disruptions.

To disable key expiry for a device, go to the [Machines](https://console.tailscale.com/admin/machines) page of the admin console, select the  icon next to the device, then select Disable key expiry.

> Warning:
>
> Disabling key expiry reduces security and can expose your network if the device or key is compromised. Only do this for trusted devices and revoke the key immediately if the device is lost or replaced. For more information, refer to [Key expiry][docs-key-expiry].

If your device's key is already expired, you can use the following command to force re-authentication:

```bash
sudo tailscale up --force-reauth
```

### Use Tailscale SSH

[Tailscale SSH][docs-tailscale-ssh] lets you manage SSH access to your machine, secure SSH access through your tailnet without exposing SSH to the public internet.

You can enable Tailscale SSH on your machine by running the following:

```bash
tailscale set --ssh
```

### Install unstable versions

We offer unstable versions of the Tailscale client for users who want to test new features and fixes before they're distributed to the wider community. If you'd like to help test new features, you can download and install unstable clients from the [Tailscale Packages - unstable track][pk-unstable] page.

For more information, refer to [Tailscale client versions and release tracks][docs-versions].

## Troubleshooting

### Issues using the install script

If the install script fails, it displays diagnostic output information in the terminal session. Include this output when contacting our [support team][co-support].

### Missing kernel modules

Tailscale requires the tun kernel module. Most distributions include this by default. If you encounter errors about missing tun, load it manually:

```bash
sudo modprobe tun
```

To load it automatically on boot, add tun to /etc/modules or /etc/modules-load.d/tun.conf.

### Disable logging

By default, Tailscale sends logs to Tailscale servers about device connectivity to a tailnet. We use this data to diagnose and troubleshoot issues when users reach out to Tailscale with an issue. To disable logging:

Edit /etc/default/tailscaled and add:

```
TS_NO_LOGS_NO_SUPPORT=true
```

Or add --no-logs-no-support to the FLAGS variable.

> Warning:
>
> Disabling logs may prevent Tailscale from providing technical support.

[co-download]: /download/linux

[co-support]: /contact/support

[docs-key-expiry]: /docs/features/access-control/key-expiry

[docs-tailscale-ssh]: /docs/features/tailscale-ssh

[docs-tailscaled]: /docs/reference/tailscaled

[docs-versions]: /docs/reference/tailscale-client-versions

[pk-stable-binaries]: https://pkgs.tailscale.com/stable/#static

[pk-stable]: https://pkgs.tailscale.com/stable/#linux

[pk-unstable]: https://pkgs.tailscale.com/unstable/#linux

[xt-install-arch]: https://wiki.archlinux.org/title/Tailscale

[xt-install-nixos]: https://wiki.nixos.org/wiki/Tailscale
