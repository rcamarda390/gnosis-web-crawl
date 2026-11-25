---
title: "Tailscale quickstart"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/how-to/quickstart.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale quickstart."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-quickstart-2.md
---

# Tailscale quickstart

> Source: https://tailscale.com/docs/how-to/quickstart.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale quickstart.

Last validated Jan 5, 2026

Welcome! Follow the steps in this topic to create your own private Tailscale network (known as a tailnet), or watch the following video to get started with Tailscale and set up some useful features.

> Note:
>
> The following related video provides additional context and examples.

[How to get started with Tailscale in under 10 minutes (video)](https://www.youtube.com/watch?v=sPdvyR7bLqI)

## Create a tailnet

1. Go to [tailscale.com][co-home] and select Get Started. Alternatively, you can [download and install][docs-installation] the Tailscale client on your device, then [sign up](https://login.tailscale.com/start).

2. On the Sign up with your identity provider page, log in using a [single sign-on (SSO) identity provider][docs-sso-providers] account.

   > Note:
   >
   > If you sign up using a custom-owned domain, you are automatically enrolled in the [Enterprise][co-pricing] plan for a 14-day trial. If you sign up using a public domain email account such as @gmail.com, you are automatically enrolled in the [Personal][co-pricing] plan, which entitles you to six free users and many of the features offered in the Enterprise plan. You can always change your plan. For more information, refer to [Manage your plan][docs-manage-plans].

3. On the Welcome to Tailscale page, select either Business use or Personal use.

4. On the Let's add your first device page, select the OS that corresponds to the device you are using to download and install the client. Authenticate the client using the same credentials that you used to create the tailnet in step 2.

   Once you are authenticated, the device will appear in the browser window.

5. On the Next, add a second device page, select the OS for another machine to add to the tailnet. Copy the link and send it to the second device. After the second device is authenticated, both devices will display.

6. Select Take me home. You will be redirected to the Tailscale [admin console](https://console.tailscale.com/admin). This interface lets you control most aspects of your tailnet including users, devices, DNS, permissions, authentication keys, and more.

## Rename devices

Every device added to a tailnet, including servers, nodes, phones, and personal computers is assigned a unique name generated from the device's OS hostname. This name is displayed in the [Machines](https://console.tailscale.com/admin/machines) page of the admin console. You can also [rename a device][docs-machine-names-rename] to help you locate and organize devices in the Machines page list.

## Use MagicDNS

[MagicDNS][docs-magicdns] makes communicating with devices across your tailnet easier by allowing you to use the name listed in the Machines page of the admin console instead of an IP address. This works using automatically assigned OS hostnames or renamed device names. MagicDNS is enabled by default, and we recommend you keep it enabled.

## Invite users

There are two types of tailnet user invites.

Team member invites are for users who will authenticate using the same identity provider you used when creating the tailnet.

External invites are for users who are not part of your custom domain, such as contractors, friends, and family.

### Team members

If your tailnet uses a custom domain (example.com), users with email addresses with the same domain can log in without needing an invite. Alternatively, you can send [team member invites][docs-invite-team-members] to notify them to join.

### External users

To invite external users to a tailnet, open the [Users](https://console.tailscale.com/admin/users) page of the admin console, select Invite external users, and choose one of the following options:

* Invite via email to send one or more invites.
* Copy invite link to share the invite link with others.

When users select the link, they will be directed to the Tailscale login page, where they can authenticate using a [supported single sign-on (SSO) identity provider][docs-sso-providers] account. Once they are authenticated, users are added on the Users page of the admin console.

For more information, refer to [Invite any user to your tailnet][docs-invite-any-user].
