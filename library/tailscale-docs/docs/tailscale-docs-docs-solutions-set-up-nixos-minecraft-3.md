---
title: "Tailscale on NixOS: A New Minecraft Server in Ten Minutes: Step 2: DigitalOcean Setup"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/set-up-nixos-minecraft.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale on NixOS: A New Minecraft Server in Ten Minutes: Step 2: DigitalOcean Setup."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-set-up-nixos-minecraft.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-set-up-nixos-minecraft-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-set-up-nixos-minecraft-4.md
---

# Tailscale on NixOS: A New Minecraft Server in Ten Minutes

> Source: https://tailscale.com/docs/solutions/set-up-nixos-minecraft.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale on NixOS: A New Minecraft Server in Ten Minutes: Step 2: DigitalOcean Setup.

## Step 2: DigitalOcean Setup

Now let's get this put into a new DigitalOcean server. Open a new text editor
window and create a file called user-data.yaml. Copy this template into it:

```yaml
#cloud-config
write_files:
  - path: /etc/nixos/host.nix
    permissions: "0644"
    content: |
      { pkgs, config, ... }:

      {

      }

runcmd:
  - curl https://raw.githubusercontent.com/elitak/nixos-infect/master/nixos-infect | PROVIDER=digitalocean NIXOS_IMPORT=./host.nix NIX_CHANNEL=nixos-20.09 bash 2>&1 | tee /tmp/infect.log
```

At the time of this topic being written, DigitalOcean doesn't have a NixOS
image by default. So we will use
[nixos-infect][xt-gh-nixos-infect] in order
to automatically replace our Ubuntu installation with a NixOS one. We are also
going to use it to automatically configure the server with the host.nix file
we just made.

Copy the contents of host.nix into the content value of the write_files
block. Be sure to indent the file by four spaces so that it will work as YAML
user data. When you are done you should have a file that looks something like
[this reference file][xt-gh-gist-gloud].

Now that you have the cloud configuration, let's launch the server in the cloud.

Open the DigitalOcean control panel and select Create and then select Droplets.
Choose an Ubuntu 20.04 image and a plan with at least 4 GB of ram (the Minecraft
server needs a lot of resources, unfortunately).

The droplet config using Ubuntu 20.04 and a droplet with 4 GB of RAM

Then choose a data center near you and enable the IPv6 and User Data options.
Paste the contents of your user-data.yaml file into the text box that shows
up. Choose your SSH key in the list of SSH keys that shows up and then give the
droplet a hostname, such as minecraft. If you want you can enable backups.

The droplet user data pasted into the user data field

## Step 2: DigitalOcean Setup (cont. 1)

Once you have everything set up, select the large green button labeled Create
Droplet. It may take up to ten minutes to install and configure NixOS. Once everything is
done setting up, you should be able to verify that your server is in your Tailscale network.

## Step 3: Play Minecraft

Once it shows up in your network list, you can fire up your Minecraft
client and connect to your new server. You may need to select a slightly older
version of Minecraft if the in-game UI tells you to use an older version of
Minecraft. You can adjust the Minecraft version you are running using
[the launcher UI][xt-minecraft-change-versions].

The host information in the Tailscale control panel

The minecraft server connection UI

An in-game screenshot of the author's Minecraft avatar in a forest biome
