---
title: "Use ufw to lock down an Ubuntu server"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/how-to/secure-ubuntu-server-with-ufw.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Use ufw to lock down an Ubuntu server."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-secure-ubuntu-server-with-ufw-2.md
---

# Use ufw to lock down an Ubuntu server

> Source: https://tailscale.com/docs/how-to/secure-ubuntu-server-with-ufw.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use ufw to lock down an Ubuntu server.

Last validated Jan 5, 2026

Any server on the public internet is bound to be attacked by bots looking
for weak or leaked passwords and unsafely configured services. Even security
experts can misconfigure a database, or an unwitting member of the team can
accidentally open up a vulnerability, leaving your devices or network open to
attack.

> Note:
>
> If you have an existing server, you can view this bot traffic by running
> sudo less /var/log/auth.log. If your server is like many on the web,
> there may be a number of "invalid user admin" or "invalid user test" entries.

Tailscale simplifies network security by letting you keep your servers away
from the public web, while keeping it easy to connect.

The best way to secure a server with Tailscale is to accept connections from
Tailscale, and ignore any public internet traffic. Since your Tailscale network
is invisible, except to those in your network, attackers won't even be able to
find it.

## Prerequisites

Before you begin this guide, you'll need an Ubuntu server to secure. This guide
assumes you're setting up a [DigitalOcean Ubuntu server][xt-digital-ocean-linux-distros],
but the steps should be similar for most hosting providers and versions of Ubuntu.

You'll also need a Tailscale network, known as a tailnet. For information about creating a tailnet, refer to the [Tailscale quickstart][docs-install].

Next, you'll need to install the Tailscale client on your local machine and log in.

[Download Tailscale](https://tailscale.com/download)

We'll follow the same steps on the Ubuntu server next.

## Step 1: SSH into your new Ubuntu server

After spinning up a new server, SSH into it with your account details.

```shell
ssh <username>@<server host ip>
```

## Step 2: Install Tailscale on your Ubuntu server

1. Install Tailscale using the one-line script below, or read our [detailed install instructions for Ubuntu][co-download-linux]

   ```shell
   curl -fsSL https://tailscale.com/install.sh | sh
   ```

2. Authenticate and connect your machine to
   your Tailscale network

   ```shell
   sudo tailscale up
   ```

3. (Optional) If you signed in with a custom domain (not a @gmail.com address) visit the [admin console](https://console.tailscale.com/admin) and authorize your new endpoint.

4. (Optional) Disable key expiry for this server

As a security feature, Tailscale requires periodic reauthentication. To prevent getting locked out, you may want to disable expiry on certain endpoints, such as this trusted server. Disable key expiry by following [these instructions][docs-key-expiry].

> Note:
>
> If you leave key expiry on, be familiar with how to regain server access. For example, DigitalOcean provides access via a [droplet console][xt-digital-ocean-console].

## Step 3: SSH over Tailscale

An important step — since we're about to restrict SSH access to be only over
Tailscale, we'll exit the machine and re-SSH with our Tailscale IP.

First, [find and copy your machine's Tailscale IP][docs-ip-and-dns-addresses]. The
easiest way to do this is to run

```shell
tailscale ip -4
```

And copy the 100.x.y.z shown.

Once you've found it, exit your SSH session, and start a new one with your
newly copied Tailscale IP.

```shell
ssh <username>@<copied 100.x.y.z address>
```

## Step 4: Enable ufw

For this guide, we'll use [ufw][xt-ubuntu-docs-ufw]
(Uncomplicated Firewall) to restrict non-Tailscale traffic to our server. It comes pre-installed on Ubuntu 18.04, so no installation is needed.

Before we continue editing rules, you'll need to enable ufw if it isn't already enabled.

```shell
sudo ufw enable
```
