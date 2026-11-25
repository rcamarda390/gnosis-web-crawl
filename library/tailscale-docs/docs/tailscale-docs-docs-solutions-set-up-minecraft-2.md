---
title: "Run a private Minecraft server with Tailscale: Step 2: Install Tailscale on the server"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/set-up-minecraft.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Run a private Minecraft server with Tailscale: Step 2: Install Tailscale on the server."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-set-up-minecraft.md
---

# Run a private Minecraft server with Tailscale

> Source: https://tailscale.com/docs/solutions/set-up-minecraft.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Run a private Minecraft server with Tailscale: Step 2: Install Tailscale on the server.

## Step 2: Install Tailscale on the server

Tailscale is available for essentially any modern Linux distribution, though the
installation instructions may vary slightly.

[Download Tailscale for Linux](https://tailscale.com/download/linux)

Once installed and active in the tailnet, the Minecraft bedrock_server can be
reached from any of your other Tailscale clients.

## Step 3: Play Minecraft

You'll need the Tailscale client installed, from the App Store for iOS devices
and the Play Store for Android. You'll also need the Minecraft app.

In the Minecraft app, select Play, and then select the Servers tab. There will be a
number of promoted third-party servers in the list, but scrolling to the
bottom there will be a button to Add Server.

Minecraft Server list scrolled to the bottom with a button to Add Server

Add the details of the server just created, including the Tailscale IP address
(the 100.x.y.z IP address, which can be looked up in the Tailscale app or in the [Machines](https://console.tailscale.com/admin/machines) page of the admin console).

Typing in the server name with a server address of 100.99.98.97

You'll be asked to login to XBox Live before being allowed to connect to the
server. live.com accounts are free, and you don't have to have an XBox to
create one. Tailscale never receives the live.com account, Minecraft only
requires it before connecting.

[docs-firewall-ports]: /docs/reference/faq/firewall-ports
