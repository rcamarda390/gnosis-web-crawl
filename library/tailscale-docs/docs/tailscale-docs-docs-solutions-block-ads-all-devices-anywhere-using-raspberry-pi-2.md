---
title: "Block ads on all your devices from anywhere using a Raspberry Pi: Step 1: Install and configure Pi-hole (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/block-ads-all-devices-anywhere-using-raspberry-pi.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Block ads on all your devices from anywhere using a Raspberry Pi: Step 1: Install and configure Pi-hole (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-block-ads-all-devices-anywhere-using-raspberry-pi.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-block-ads-all-devices-anywhere-using-raspberry-pi-3.md
---

# Block ads on all your devices from anywhere using a Raspberry Pi

> Source: https://tailscale.com/docs/solutions/block-ads-all-devices-anywhere-using-raspberry-pi.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Block ads on all your devices from anywhere using a Raspberry Pi: Step 1: Install and configure Pi-hole (cont. 1).

## Step 1: Install and configure Pi-hole (cont. 1)

* Select OK to proceed.
* In the Static IP Address section, select Yes to use the current IP address for the Raspberry Pi, and select Continue. This ensures the Raspberry Pi always has the same address and devices can reach the Pi-hole DNS server consistently and reliably. Alternatively, you can select Skip and configure a static IP address for the Raspberry Pi in your router's DHCP settings.
* In the Select Upstream DNS Provider section, select a common DNS provider, then select OK. Pi-hole only blocks ads for the lists of sites that are configured in its settings. If Pi-hole does not recognize the site, it passes the request to the DNS server that you specify here.
* In the Blocklists section, select Yes to use the [Steven Black unified host list][xt-github-stevenblack]. This is a reliable and community-maintained block list that combines many ad, tracker, and malware lists into one single list for broad protection.
* In the Web Admin Interface section, select Yes to install the GUI interface that lets you manage all the Pi-hole settings.
* In the Web Server section, select Yes, as this is necessary to use the web admin interface.
* In the Enable Query Logging section, select whether you want Pi-hole to record every DNS request your devices make. You can use this information to modify the settings in Pi-hole to suit your needs.
* In the Select a privacy mode for FTL, select the level of detail that Pi-hole logs collect, then select Continue. The installer returns you to the command line.

Before you access the Pi-hole web admin interface, change your Pi-hole password from the default, which is blank.

If you are using Pi-hole v6, use the following command, then enter and re-enter your new password:

```shell
pihole setpassword
```

> Note:
>
> If you are using Pi-hole v5, use the following command. then enter and re-enter your new password:
>
> ```shell
> pihole -a -p
> ```

## Step 1: Install and configure Pi-hole (cont. 2)

After the initial setup is complete, go to http://<raspberry-pi>/admin, where <raspberry-pi> is the IP address for the Raspberry Pi and enter the new password.

When a device connects to a tailnet, it's assigned a 100.x.x.x IP address on the tailscale0 interface, in addition to the existing local IP address, such as 192.168.x.x on interface eth0. So you need to configure Pi-hole to listen on the Tailscale interface.

In the Pi-hole web admin interface, go to Settings, then DNS, and in the upper right-hand corner, toggle the Basic button to Expert to display advanced settings. Within the Interface settings section, check the Permit all origins box.

> Warning:
>
> If you enable Permit all origins, ensure:
>
> * Your Raspberry Pi is behind a firewall.
> * You secure the Pi-hole web admin interface with a strong password to reduce security risks.

Next, you'll create your personal tailnet.

## Step 2: Create your tailnet

To create a tailnet, [download][co-download] and install the client on a device such as a phone or laptop, and log in using your existing identity provider. Choose the Personal option and follow the remaining instructions to complete the process. Your personal tailnet is now configured and ready to use.

Select a type of tailnet.

Now go to the [Machines](https://console.tailscale.com/admin/machines) page of the admin console to confirming it's connected to your tailnet. The admin console is where you can manage the users, devices, and permissions for your tailnet.

Machines page of the admin console.

Next, you'll install and configure Tailscale on your Raspberry Pi.
