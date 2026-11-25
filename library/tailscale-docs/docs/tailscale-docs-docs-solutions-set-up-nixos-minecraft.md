---
title: "Tailscale on NixOS: A New Minecraft Server in Ten Minutes"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/set-up-nixos-minecraft.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale on NixOS: A New Minecraft Server in Ten Minutes."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-set-up-nixos-minecraft-2.md
---

# Tailscale on NixOS: A New Minecraft Server in Ten Minutes

> Source: https://tailscale.com/docs/solutions/set-up-nixos-minecraft.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale on NixOS: A New Minecraft Server in Ten Minutes.

Last validated Feb 2, 2026

NixOS is a Linux distribution built from the ground up to deploy
services. Tailscale is a peer-to-peer VPN built to securely connect
devices. This topic describes how to set up a brand new
Minecraft server (exposed only over Tailscale) in ten minutes on DigitalOcean.

## Prerequisites

Before you begin, you need the following:

* A [Tailscale account](https://login.tailscale.com/start). You don't need to pay for Tailscale, as the scenario in this topic is possible on the [Personal plan][co-pricing].
* A [DigitalOcean][xt-digitalocean] account.
* A [Minecraft][xt-minecraft] Java Edition account.

## Step 1: Write the NixOS Configuration File

In NixOS one of the core principles is that the entire system is configurable
with a modular language called Nix. This lets you configure everything
using a common syntax so you don't need to remember every configuration file
format for every service you use. As such, you can configure an entire system
from a single file.

Let's make a new configuration file called host.nix and set up a system that
has Tailscale start up on boot:

```nix
{ config, pkgs, ... }:

{
  # make the tailscale command usable to users
  environment.systemPackages = [ pkgs.tailscale ];

  # enable the tailscale service
  services.tailscale.enable = true;
}
```

This will have Tailscale start up, however to authenticate to Tailscale we need to take a few more steps. First, visit the [Keys](https://console.tailscale.com/admin/settings/keys) page in the admin console.

Create a new one-time use auth key and then copy it to your notes. We will use it
below.

With this key we can write a [systemd oneshot unit][xt-digitalocean-systemd] that will log in to Tailscale using this key.

> Note:
>
> A systemd oneshot job is something that systemd expects to be run once as
> opposed to being a persistent service. The above DigitalOcean tutorial explains
> this in more detail.

Copy this configuration below the services.tailscale.enable line in your
host.nix file:

## Step 1: Write the NixOS Configuration File (cont. 1)

```nix
# ...

# create a oneshot job to authenticate to Tailscale
systemd.services.tailscale-autoconnect = {
  description = "Automatic connection to Tailscale";

  # make sure tailscale is running before trying to connect to tailscale
  after = [ "network-pre.target" "tailscale.service" ];
  wants = [ "network-pre.target" "tailscale.service" ];
  wantedBy = [ "multi-user.target" ];

  # set this service as a oneshot job
  serviceConfig.Type = "oneshot";

  # have the job run this shell script
  script = with pkgs; ''
    # wait for tailscaled to settle
    sleep 2

    # check if we are already authenticated to tailscale
    status="$(${tailscale}/bin/tailscale status -json | ${jq}/bin/jq -r .BackendState)"
    if [ $status = "Running" ]; then # if so, then do nothing
      exit 0
    fi

    # otherwise authenticate with tailscale
    ${tailscale}/bin/tailscale up -authkey <your-auth-key>
  '';
};
```

Make sure to replace <your-auth-key> with the auth key you got from the Tailscale admin console. Without this auth key your VPS cannot connect to Tailscale.

> Warning:
>
> The auth key is hard-coded in this configuration file. This offers no protection of the auth key if anyone else has access to the configuration file. For options on protecting secrets in NixOS, refer to the NixOS [Comparison of secret managing schemes][xt-nixos-secret-manage] topic. For general information about protecting Tailscale auth keys, refer to [Securely handle an auth key][docs-secure-auth-key-cli].

Now that we have Tailscale configured to authenticate and connect to your
network, let's enable the lightweight NixOS firewall so that we can only allow
Minecraft traffic over Tailscale. The [NixOS manual][xt-nixos-sec-firewall] has more details, but at a high level we need to:
