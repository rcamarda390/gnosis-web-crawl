---
title: "MagicDNS: Fully qualified domain names vs. machine names"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/magicdns.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use MagicDNS: Fully qualified domain names vs. machine names."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-magicdns.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-magicdns-3.md
---

# MagicDNS

> Source: https://tailscale.com/docs/features/magicdns.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MagicDNS: Fully qualified domain names vs. machine names.

## Fully qualified domain names vs. machine names

Under the hood, MagicDNS generates a fully qualified domain name for every device on your Tailscale network (known as a tailnet). The fully qualified domain name is made up of two parts:

1. A [machine name][docs-machine-names], which you can change.
2. Your [tailnet DNS name][docs-tailnet-name-tailnet-dns]. You can find your tailnet DNS name in the [DNS](https://console.tailscale.com/admin/dns) page of the admin console.

An example of 'monitoring.yak-bebop.ts.net' as a fully qualified domain name. The 'monitoring' segment is identified as the machine name. The 'yak-bebop.ts.net' segment is identified as the tailnet name.

> Note:
>
> Previously, you might have used a [tailnet name][docs-tailnet-name] ending in .beta.tailscale.net. If so, migrate to the new tailnet name ending in .ts.net. Support for the existing beta.tailscale.net name ended on September 13, 2024.

The table below shows how some example machine names and domains combine to create the full domain name.

Machine Name
Tailnet Name
Fully Qualified Domain Name

monitoring
yak-bebop.ts.net

monitoring.yak-bebop.

ts.net

johns-iphone-6s
tailab12.ts.net

johns-iphone-6s.tailab12.

ts.net

free-form
example.ts.net

free-form.example.

ts.net

Full domain names can be cumbersome to type, so when you enable MagicDNS, Tailscale automatically adds [search domains][docs-dns-using-settings] to your network. With these search domains you only need to type the machine name to access a device.

For the *yak-bebop* network, the following two commands are equivalent:

```shell
ping monitoring
ping monitoring.yak-bebop.ts.net
```

In most situations, you'll want to use the machine name. But for security reasons, accessing [devices shared with you][docs-sharing] requires using the full domain name.

You can find the full domain name of any device in your network by opening its page from the [Machines](https://console.tailscale.com/admin/machines) page of the admin console.

## Disabling MagicDNS

MagicDNS can be disabled for your whole network by toggling the same button you used to enable it in the [DNS](https://console.tailscale.com/admin/dns) page of the admin console.

If you are experiencing trouble with MagicDNS on a particular device and wish to disable it only there, the current solution is to stop accepting network DNS settings in general.

On Linux, stop accepting DNS with:

```shell
tailscale set --accept-dns=false
```

On macOS, stop accepting DNS by selecting the Tailscale menu bar icon. From here, select Preferences, and then you can uncheck Use Tailscale DNS settings from the menu.

On Windows, stop accepting DNS by holding SHIFT while right-clicking on the Tailscale system tray icon, and deselecting Use Tailscale DNS from the menu.

In the future, we will have robust enough DNS configuration and resolution logic that disabling MagicDNS separately will never be necessary. At this point, the toggle will disappear.
