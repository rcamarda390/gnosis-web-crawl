---
title: "Tailscale on NixOS: A New Minecraft Server in Ten Minutes: Next Steps"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/set-up-nixos-minecraft.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale on NixOS: A New Minecraft Server in Ten Minutes: Next Steps."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-set-up-nixos-minecraft.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-set-up-nixos-minecraft-3.md
---

# Tailscale on NixOS: A New Minecraft Server in Ten Minutes

> Source: https://tailscale.com/docs/solutions/set-up-nixos-minecraft.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale on NixOS: A New Minecraft Server in Ten Minutes: Next Steps.

## Next Steps

If you want to administer your Minecraft server, you can add the mcrcon package to your system configuration next to the tailscale package:

```
environment.systemPackages = with pkgs; [ tailscale mcrcon ];
```

Then you can connect to the Minecraft server command line with this command:

```shell
mcrcon -p hunter2
```

If you adjusted the rcon password above, you will need to adjust this command to
include that new password. From there you can change game modes, adjust the time
of day and anything else you want.

You can use [node sharing][docs-sharing] to invite people you trust to your server, so they can join your adventure.

If you want to make configuration changes to your server after you provision it,
edit the /etc/nixos/host.nix file in your favorite text editor (such as nano).
The [NixOS manual][xt-nixos-sec-firewall] should help guide you if you want to install more services (such as backups using [BorgBackup][xt-nixos-borgbackup] or anything else listed in the [options][xt-nixos-search]). The cloud's the limit!

> Note:
>
> Refer to this [BorgBackup guide][xt-xe-borgbackup].

[co-pricing]: /pricing

[docs-secure-auth-key-cli]: /docs/features/access-control/auth-keys/how-to/secure-auth-keys

[docs-sharing]: /docs/features/sharing

[xt-digitalocean-systemd]: https://www.digitalocean.com/community/tutorials/understanding-systemd-units-and-unit-files#the-service-section

[xt-digitalocean]: https://www.digitalocean.com

[xt-gh-gist-gloud]: https://gist.github.com/Xe/b2f26ae62e7ff6f6030e4a94ed3e2707

[xt-gh-nixos-infect]: https://github.com/elitak/nixos-infect

[xt-minecraft-change-versions]: https://help.minecraft.net/hc/en-us/articles/360034754852-Changing-game-versions-

[xt-minecraft]: https://www.minecraft.net/en-us

[xt-nixos-borgbackup]: https://nixos.org/manual/nixos/stable/index.html#module-borgbase

## Next Steps (cont. 1)

[xt-nixos-minecraft]: https://search.nixos.org/options?show=services.minecraft-server.dataDir&from=0&size=30&sort=relevance&query=services.minecraft-server

[xt-nixos-search]: https://search.nixos.org/options

[xt-nixos-sec-firewall]: https://nixos.org/manual/nixos/stable/index.html#sec-firewall

[xt-nixos-secret-manage]: https://nixos.wiki/wiki/Comparison_of_secret_managing_schemes

[xt-xe-borgbackup]: https://xeiaso.net/blog/borg-backup-2021-01-09/
