---
title: "Block ads on all your devices from anywhere using a Raspberry Pi"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/block-ads-all-devices-anywhere-using-raspberry-pi.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Block ads on all your devices from anywhere using a Raspberry Pi."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-block-ads-all-devices-anywhere-using-raspberry-pi-2.md
---

# Block ads on all your devices from anywhere using a Raspberry Pi

> Source: https://tailscale.com/docs/solutions/block-ads-all-devices-anywhere-using-raspberry-pi.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Block ads on all your devices from anywhere using a Raspberry Pi.

Last validated Dec 15, 2025

Online ads slow down browsing, reduce privacy, and create security risks. They can track activity without consent, carry malicious code, and many consume extra data and battery life with large images, animations, and videos. Ads can also interrupt the experience with pop-ups and auto-playing content. Blocking ads can help stop trackers, speed up browsing, save data, and make websites cleaner and easier to use.

One method to block ads on devices in a network is to install [Pi-hole][xt-pi-hole] software on a Raspberry Pi device. Pi-hole acts as your network's DNS server and filters requests to ad and tracking servers before they reach devices, providing protection across the network without requiring additional software on the devices themselves.

Combining Pi-hole with Tailscale provides the same protection beyond a home network. Tailscale creates a secure, private network that lets users remotely use the Pi-hole DNS server anywhere, enabling consistent ad blocking and privacy benefits at home, on public Wi-Fi, or while traveling.

The benefits of blocking ads using a Raspberry Pi and Pi-hole with a Tailscale network (known as a tailnet) include:

* Ad blocking on your devices, whether you're at home or away.
* A Raspberry Pi is a cost-effective hardware solution.
* A Raspberry Pi consumes very little power, so you can always leave it on and connected.
* Pi-hole is a free and open source software.
* Tailscale is free with the Personal plan that supports up to 6 users, unlimited user devices, and 50 tagged devices.

> Tip:
>
> While the instructions in this topic describe how to configure Pi-hole as the DNS server for blocking ads in your tailnet, you can also configure your router's DNS settings to point to the Raspberry Pi to use Pi-hole ad blocking across your entire network.

## Prerequisites

To follow this guide, you need:

* A device, such as a phone or laptop, to log in and create the tailnet. Tailscale runs on most operating systems, including Linux, Windows, macOS, iOS, and Android.
* An email account that uses a [single sign-on (SSO) identity provider][docs-sso-providers], such as Apple, Google, or Microsoft.
* A Raspberry Pi Model B or later, with a minimum of 2 GB of free space and 512 MB of RAM.
* Raspberry Pi OS (latest version) installed on your Raspberry Pi.
* Access to the Raspberry Pi OS command line interface (CLI). If you want to use the Raspberry Pi OS desktop, you can use the Terminal application. If you want to access the Raspberry Pi from another computer in your network, you'll need access to the CLI using a terminal client or command prompt on your computer.

## Step 1: Install and configure Pi-hole

To install Pi-hole directly from the Raspberry Pi OS desktop, open the Terminal application. If you want to access the Raspberry Pi from another computer in your network, you can access the CLI from a terminal client or command prompt using the command ssh <username>@<ip-address>, where <username> is the user name and <ip-address> is the local IP address for the Raspberry Pi.

Make sure your Raspberry Pi software packages are up to date:

```shell
sudo apt update
sudo apt upgrade -y
```

Now download and install Pi-hole:

```shell
curl -sSL https://install.pi-hole.net | bash
```

> Warning:
>
> Attackers can exploit curl with | bash. Review the code contained in this script before installing. You can do so by visiting the https://install.pi-hole.net URL from a web browser. Alternatively, you can install Pi-hole using [another method][xt-pi-hole-install].

An installer displays in the terminal session, where you can configure the basic Pi-hole settings. Configure the initial setup for Pi-hole and access the Pi-hole web admin interface.
