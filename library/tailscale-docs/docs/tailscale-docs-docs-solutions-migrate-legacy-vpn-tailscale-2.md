---
title: "Migrate from a legacy VPN to Tailscale: Create your first tailnet"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/migrate-legacy-vpn-tailscale.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Migrate from a legacy VPN to Tailscale: Create your first tailnet."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-migrate-legacy-vpn-tailscale.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-migrate-legacy-vpn-tailscale-3.md
---

# Migrate from a legacy VPN to Tailscale

> Source: https://tailscale.com/docs/solutions/migrate-legacy-vpn-tailscale.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate from a legacy VPN to Tailscale: Create your first tailnet.

## Create your first tailnet

Begin your migration to a Tailscale network (known as a tailnet) by installing the Tailscale client on a single device and logging in with the identity provider that you already use. This process automatically creates the tailnet for you.

1. Go to the [Sign up](https://login.tailscale.com/start) page of the admin console and log in using a [single sign-on (SSO) identity provider][docs-sso-providers] account.
2. On the Welcome to Tailscale page, select Business use or Personal use. If you plan to use this network with a team at work, select Business use. If you plan to use this network at home or with friends and family, select Personal use.

Choosing use case for tailnet creation.

   After you make your selection, select Next.
3. On the Let's add your first device page, select the operating system (OS) that corresponds to the device you are using.

Choosing an operating system for client installation.

   Depending on your OS, you have an opportunity to download the Tailscale client or copy a command script. Install the client by using the download or script as needed for your device.
4. When prompted to authenticate the client, log in using the same credentials that you used to create the tailnet in Step 1. Once authenticated, your device appears in the browser window.

First device displayed in the browser window.

With your tailnet created and one device added, you'll connect another device so you can make a network connection between the two devices.

## Add a second device to your tailnet

To observe connectivity within your tailnet, add another device.

1. On another device, go to [https://tailscale.com/download][co-download]. Install the Tailscale client by using the download or script as needed for your device, then log in at the Tailscale [Login](https://login.tailscale.com/login) page, using the same credentials that you used for your first device.

2. Open the [Machines](https://console.tailscale.com/admin/machines) page of the Tailscale admin console. You manage your tailnet devices in the Machines page. Your two devices are in the list, with information such as the device name, IP address, who manages it, and so on.

View of the tailnet machines.

3. Open the [Users](https://console.tailscale.com/admin/users) page of the admin console. You manage your tailnet users on this page. Your email account is in the list.

View of the tailnet users.

   Because you created the tailnet, your [user role][docs-user-roles] is Owner, which has complete admin access for your tailnet. When other users join your tailnet, you or others that are admins can set their role. A user's role helps determine their access to resources in your tailnet. For example, the [Admin][docs-user-roles-admin] role has more access to resources than the [Member][docs-user-roles-member] role, as shown in the [Permission matrix][docs-user-roles-permission-matrix].

> Note:
>
> Unlike some VPNs, which require a dedicated server maintained by you to manage your network, the Tailscale admin console runs on Tailscale's platform.

With two devices in your tailnet, you can now verify connectivity between the devices.
