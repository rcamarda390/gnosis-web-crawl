---
title: "Access remote desktops using Windows RDP: Further exploration"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/access-remote-desktops-using-windows-rdp.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Access remote desktops using Windows RDP: Further exploration."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-access-remote-desktops-using-windows-rdp.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-access-remote-desktops-using-windows-rdp-3.md
---

# Access remote desktops using Windows RDP

> Source: https://tailscale.com/docs/solutions/access-remote-desktops-using-windows-rdp.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access remote desktops using Windows RDP: Further exploration.

## Further exploration

* [Invite other users][docs-invite-any-user] to your tailnet to let them route their device traffic.
* Configure ad blocking for your tailnet using [Raspberry Pi][docs-pi-hole], [Control D][docs-control-d], or [NextDNS][docs-nextdns].
* Configure a device in your tailnet to [route your tailnet traffic][docs-exit-nodes] for secure browsing wherever you are.
* Configure a device in your tailnet as a [subnet router][docs-subnets] to remotely access home network devices that don't have Tailscale installed, such as printers or smart home devices.

[co-download]: /download

[docs-control-d]: /docs/integrations/control-d

[docs-exit-nodes]: /docs/features/exit-nodes/how-to/setup

[docs-invite-any-user]: /docs/features/sharing/how-to/invite-any-user

[docs-key-expiry]: /docs/features/access-control/key-expiry

[docs-magic-dns]: /docs/features/magicdns

[docs-mdm-keys-unattended]: /docs/features/tailscale-system-policies#set-unattended-mode

[docs-nextdns]: /docs/integrations/nextdns

[docs-pi-hole]: /docs/solutions/block-ads-all-devices-anywhere-using-raspberry-pi

[docs-run-unattended]: /docs/how-to/run-unattended

[docs-sso-providers]: /docs/integrations/identity

[docs-subnets]: /docs/features/subnet-routers/how-to/setup

[docs-troubleshooting-windows]: /docs/reference/troubleshooting/windows

[xt-app-android]: https://play.google.com/store/apps/details?id=com.microsoft.rdc.androidx

[xt-app-ios]: https://apps.apple.com/app/windows-app-mobile/id714464092

[xt-app-linux-freerdp]: https://www.freerdp.com/

[xt-app-linux-gnome]: https://apps.gnome.org/Connections/

[xt-app-linux-remmina]: https://remmina.org/

[xt-app-macos]: https://apps.apple.com/app/windows-app/id1295203466

[xt-ms-rdp-apps]: https://learn.microsoft.com/en-us/windows-app/get-started-connect-devices-desktops-apps

[xt-ms-rdp-explained]: https://learn.microsoft.com/en-us/troubleshoot/windows-server/remote/understanding-remote-desktop-protocol

## Further exploration (cont. 1)

[xt-ms-rdp-setup]: https://learn.microsoft.com/en-us/windows-server/remote/remote-desktop-services/remotepc/remote-desktop-allow-access
