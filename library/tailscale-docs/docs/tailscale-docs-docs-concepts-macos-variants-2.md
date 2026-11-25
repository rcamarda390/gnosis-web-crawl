---
title: "Three ways to run Tailscale on macOS: Which should I choose?"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/macos-variants.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Three ways to run Tailscale on macOS: Which should I choose?."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-macos-variants.md
---

# Three ways to run Tailscale on macOS

> Source: https://tailscale.com/docs/concepts/macos-variants.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Three ways to run Tailscale on macOS: Which should I choose?.

## Which should I choose?

Always start by downloading and installing our [Standalone variant macOS app][pk-stable-macos]. Install Tailscale from the Mac App Store only if you are unable to install the Standalone variant, or
if you're deploying Tailscale in an environment where relying on the Mac App Store for install and updates is essential.

> Note:
>
> Do not install the Mac App Store variant and the Standalone variant on the same machine. Having both variants running simultaneously can prevent the Tailscale extension from launching. To safely switch between macOS variants, delete the Tailscale.app currently installed, empty the Trash, and reboot your Mac before attempting to install a different variant.

### Comparison table

This table presents the major differences in functionality between the three variants:

App StoreNetwork Extension
StandaloneSystem Extension
tailscaledutun interface

Available
yes
yes
yes

GUI
yes
yes
no

CLI
yes
yes
yes

Minimum macOS
macOS Ventura 13.0
macOS Ventura 13.0
macOS Ventura 13.0

Requires Apple ID
yes
no
no

Run before login
no; sandboxed
no
yes

Keychain used
user
none; files on disk
none; files on disk

Sandboxed
yes
system ext only
no

Auto-updates
yes; managed by the App Store
yes; managed in-app (Sparkle)
no

Open Source
no
no
yes

MagicDNS
yes
yes
yes

Taildrop
yes
yes
incomplete

Funnel
no
no
yes

Exit nodes
yes
yes
partial; can advertise as exit node but cannot use them

MDM support
yes
yes
no

Can be a Tailscale SSH server
no
no
yes

Can be a Tailscale SSH client
yes
yes
yes

Supports tailscale ssh CLI command
no, must use the regular ssh command
yes
yes

Supports services collection
no
yes
yes

Compatible with Screen Time web filter
no
yes
yes

Can generate configuration reports for support
limited
yes
no

## Automating App Store installs

To automate installs of the Mac App Store version of Tailscale, the
[mas-cli tool][xt-gh-mas-cli] lets you run:

```shell
mas install 1475387142
```

## Troubleshooting

To review common macOS issues and suggestions to help resolve them, refer to the [Troubleshooting guide][docs-troubleshooting-apple].

[docs-troubleshooting-apple]: /docs/reference/troubleshooting/apple

[pk-stable-macos]: https://pkgs.tailscale.com/stable/#macos

[xt-app-store-link]: https://apps.apple.com/app/tailscale/id1475387142

[xt-apple-macos-sandbox]: https://developer.apple.com/library/archive/documentation/Security/Conceptual/AppSandboxDesignGuide/AboutAppSandbox/AboutAppSandbox.html

[xt-apple-network-extensions]: https://developer.apple.com/documentation/networkextension

[xt-apple-system-extensions]: https://developer.apple.com/system-extensions

[xt-gh-mas-cli]: https://github.com/mas-cli/mas

[xt-gh-tailscale-tailscaled-macos]: https://github.com/tailscale/tailscale/wiki/Tailscaled-on-macOS

[xt-wikipedia-tuntap]: https://en.wikipedia.org/wiki/TUN/TAP
