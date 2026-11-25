---
title: "Taildrive"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/taildrive.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Taildrive."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-taildrive-2.md
---

# Taildrive

> Source: https://tailscale.com/docs/features/taildrive.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Taildrive.

Last validated Jan 5, 2026

Taildrive lets you persistently share folders with other users and devices on your Tailscale network (known as a tailnet). Using Taildrive, you can:

* Share folders with your colleagues.
* Access files from your desktop PC or NAS server from your phone, anywhere in the world.
* Connect a backup utility, like [Duplicati][xt-duplicati] or [rclone][xt-rclone], to a Taildrive folder on your NAS.

> Note: Taildrive is currently in alpha.

## How it works

Normally, maintaining a file server requires you to manage credentials and access rules separately from the connectivity layer. Taildrive offers a file server that unifies connectivity and [access controls][docs-access-control], allowing you to share directories directly from the Tailscale client. You can then use your tailnet policy file to define which members of your tailnet can access a particular shared directory, and even define specific read and write permissions.

Beginning in version 1.64.0, the Tailscale client includes a Web-based Distributed Authoring and Versioning (WebDAV) server that runs on 100.100.100.100:8080 while Tailscale is connected. Every directory that you share receives a globally-unique path consisting of the tailnet, the machine name, and the share name: /<tailnet>/<machine>/<share>.

For example, if you shared a directory with the share name docs from the machine nas-device in the tailnet example.com, the share's path would be /example.com/nas-device/docs.

## Configure Taildrive

Taildrive's server component is only available on Linux, macOS, and Windows devices. iOS and Android devices can access directories shared from these platforms, but cannot share directories themselves.

## Enable Taildrive in the policy file

You need to be an [Owner, Admin, or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) to edit the tailnet policy file. Enabling Taildrive requires two steps: Enabling Taildrive on devices by setting a nodeAttr, and defining sharing permissions using [grants][docs-grants].

#### Add nodeAttrs to enable Taildrive on devices

To share directories or access directories shared by other devices, you need to enable Taildrive in the nodeAttrs section of your tailnet policy file. [Edit your policy file][docs-edit-tailnet-policy-file] to make this change.

For example, this policy will enable Taildrive on every member's devices. Every member of your tailnet will be able to share directories from their device and access shared directories.

```json
"nodeAttrs": [
  {
    "target": ["autogroup:member"],
    "attr": [
      "drive:share",
      "drive:access",
    ],
  }
]
```

\[Missing snippet: visual\_policy\_editor.mdx]

The following policy enables Taildrive access on all devices, but only lets tailnet administrators share directories with Taildrive.

```json
"nodeAttrs": [
  {
    // Any device can access shared directories with Taildrive
    "target": ["*"],
    "attr": ["drive:access"],
  },
  {
    // Only tailnet admins can use Taildrive to share directories
    "target": ["autogroup:admin"],
    "attr": [
      "drive:share",
      "drive:access",
    ],
  }
]
```

\[Missing snippet: visual\_policy\_editor.mdx]

#### Define sharing permissions

Now that you've enabled Taildrive on your devices, you define specific sharing permissions using [grants][docs-grants].

The broadest possible policy lets all devices access all shares in the tailnet, no matter which user or tag owns the device:

```json
"grants": [
  {
    "src": ["*"],
    "dst": ["*"],
    "app": {
      "tailscale.com/cap/drive": [{
        "shares": ["*"],
        "access": "rw"
      }]
    }
  }
]
```

\[Missing snippet: visual\_policy\_editor.mdx]
