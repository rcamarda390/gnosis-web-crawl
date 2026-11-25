---
title: "Access remote desktops using RustDesk: Step 3: Install and configure RustDesk on your devices"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/access-remote-desktops-with-rustdesk.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Access remote desktops using RustDesk: Step 3: Install and configure RustDesk on your devices."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-access-remote-desktops-with-rustdesk.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-access-remote-desktops-with-rustdesk-3.md
---

# Access remote desktops using RustDesk

> Source: https://tailscale.com/docs/solutions/access-remote-desktops-with-rustdesk.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access remote desktops using RustDesk: Step 3: Install and configure RustDesk on your devices.

## Step 3: Install and configure RustDesk on your devices

To install RustDesk on your devices, go to the [RustDesk][xt-rustdesk] site, then select Download. This redirects you to the latest available downloads page. Locate the file for your device, download, and install.

To configure the RustDesk application, open the app, go to the Security section and enable Direct IP access. At this point, you need to decide whether to rely on the default one-time password or set a permanent password. The one-time password works, but it can be inconvenient for headless or unattended devices, such as machines without a monitor or where no one is at the device to provide it. Setting a permanent password ensures you can connect every time using the same one.

> Tip:
>
> The names of settings in the RustDesk client vary across different operating systems. For more information, refer to the official [RustDesk documentation][xt-rustdesk-docs].

Next, you'll use RustDesk to connect to another device's desktop.

## Step 4: Connect to a device using RustDesk over your tailnet

When connecting to a device using RustDesk over your tailnet, you must obtain the tailnet IP address and the RustDesk password for the remote device.

To identify the Tailscale IP address for the remote device, go to the [Machines](https://console.tailscale.com/admin/machines) page of the admin console, locate the device, and copy the 100.x.x.x address for the device.

Use the following instructions for the operating system you are using to connect to another desktop.

#### macOS

To connect to a remote device, go to the Control Remote Desktop box, paste the 100.x.x.x Tailscale IP address for the device you want to connect to, then select Connect. When prompted, enter the password.

If you've previously connected and the password has not changed, you don't need to re-enter the password.

#### Windows

To connect to a remote device, go to the Control Remote Desktop box, paste the 100.x.x.x tailnet address for the device you want to connect to, then select Connect. When prompted, enter the password.

If you've previously connected and the password has not changed, you don't need to re-enter the password.

#### Linux

To connect to a remote device, go to the Control Remote Desktop box, paste the 100.x.x.x Tailscale IP address for the device you want to connect to, then select Connect. When prompted, enter the password.

If you've previously connected and the password has not changed, you don't need to re-enter the password.

#### iOS

To connect to a remote device, go to the Remote ID box, paste the 100.x.x.x tailnet address for the device you want to connect to, then select the arrow icon. When prompted, enter the password.

If you've previously connected and the password has not changed, you don't need to re-enter the password.

#### Android

To connect to a remote device, go to the Remote ID box, paste the 100.x.x.x tailnet address for the device you want to connect to, then select the arrow icon. When prompted, enter the password.

## Step 4: Connect to a device using RustDesk over your tailnet (cont. 1)

If you've previously connected and the password has not changed, you don't need to re-enter the password.

Now you can remotely and securely access a desktop over your tailnet, as if you were in physically front of it.

## Conclusion

In this guide, you configured RustDesk with Tailscale, providing a secure and server-free way to reach your devices from anywhere. By setting up a personal tailnet, installing Tailscale on your devices, and enabling RustDesk's direct IP access, you can connect directly using private tailnet addresses without relying on public servers or running your own. This approach not only reduces setup overhead but also ensures your connections stay private, making remote desktop access more reliable and easier to manage.
