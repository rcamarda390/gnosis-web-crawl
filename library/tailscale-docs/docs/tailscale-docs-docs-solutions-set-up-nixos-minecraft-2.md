---
title: "Tailscale on NixOS: A New Minecraft Server in Ten Minutes: Step 1: Write the NixOS Configuration File (cont. 2)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/set-up-nixos-minecraft.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale on NixOS: A New Minecraft Server in Ten Minutes: Step 1: Write the NixOS Configuration File (cont. 2)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-set-up-nixos-minecraft.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-set-up-nixos-minecraft-3.md
---

# Tailscale on NixOS: A New Minecraft Server in Ten Minutes

> Source: https://tailscale.com/docs/solutions/set-up-nixos-minecraft.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale on NixOS: A New Minecraft Server in Ten Minutes: Step 1: Write the NixOS Configuration File (cont. 2).

## Step 1: Write the NixOS Configuration File (cont. 2)

* Enable the firewall.
* Mark tailscale0 as a trusted interface.
* Allow anyone on the internet to connect to Tailscale's UDP port (don't worry,
  they will be rejected if they are not a part of your network).
* Allow anyone on the internet to connect to your server's SSH port (this will
  also work over Tailscale, but having it exposed over the public internet can
  help when you need to administer the server by using SSH).

We can do that with the following configuration added to the end of your
host.nix file:

```nix
# ...
networking.firewall = {
  # enable the firewall
  enable = true;

  # always allow traffic from your Tailscale network
  trustedInterfaces = [ "tailscale0" ];

  # allow the Tailscale UDP port through the firewall
  allowedUDPPorts = [ config.services.tailscale.port ];

  # let you SSH in over the public internet
  allowedTCPPorts = [ 22 ];
};
```

Now we can configure the Minecraft server. The [Minecraft options][xt-nixos-minecraft] expose a number of settings you can use to configure your server however you want. Note that you *must* set the EULA agreement to true yourself. The Minecraft server is a closed-source program, so you must give NixOS permission to use closed source packages.

## Step 1: Write the NixOS Configuration File (cont. 3)

```nix
# ...
services.minecraft-server = {
  enable = true;
  eula = false; # set to true if you agree to Mojang's EULA: https://account.mojang.com/documents/minecraft_eula
  declarative = true;

  # see here for more info: https://minecraft.gamepedia.com/Server.properties#server.properties
  serverProperties = {
    server-port = 25565;
    gamemode = "survival";
    motd = "NixOS Minecraft server on Tailscale!";
    max-players = 5;
    enable-rcon = true;
    # This password can be used to administer your minecraft server.
    # Exact details as to how will be explained later. If you want
    # you can replace this with another password.
    "rcon.password" = "hunter2";
    level-seed = "10292992";
  };
};

# enable closed source packages such as the minecraft server
nixpkgs.config.allowUnfree = true;
```

Now we have everything we need. We set up Tailscale, we configured an automatic
login to Tailscale, we set up the firewall so that it rejects all incoming
traffic (except for traffic from your Tailscale network), and we
configured the Minecraft server so that you can play in survival mode.
