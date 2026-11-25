---
title: "Host a private web server with Docker: Create a tag for your web server device"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/host-private-server-docker.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Host a private web server with Docker: Create a tag for your web server device."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-host-private-server-docker.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-host-private-server-docker-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-host-private-server-docker-5.md
---

# Host a private web server with Docker

> Source: https://tailscale.com/docs/solutions/host-private-server-docker.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Host a private web server with Docker: Create a tag for your web server device.

## Create a tag for your web server device

Tailscale [tags][docs-tags] let you authenticate and identify non-user devices. A tag consists of an identifier and the users and groups that can apply the tag. Create a tag:private-web tag so you can write a rule that targets the web server by role instead of by device name. The rule then keeps working if you rebuild the host or move the container to a different device.

1. Go to the [Visual editor](https://console.tailscale.com/admin/acls/visual) tab of the admin console.

2. Select Tags, and then select Create tag.

3. For Tag name, enter private-web.

4. Leave Tag owner empty. With no tag owner defined, only [Owners, Admins, and Network admins](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) can apply tag:private-web.

   > Note:
   >
   > Applying a tag is a separate permission from reaching the web server. To let the people who use the web server tag devices themselves, add group:web-users as a tag owner.

5. (Optional) For Note, enter any note you'd like to keep for this tag.

6. Select Save tag.

The visual editor writes the following to your tailnet policy file:

```json
"tagOwners": {
  "tag:private-web": [],
}
```

Apply the tag to your Docker host by running the following [tailscale up][docs-tailscale-up] command on it:

```shell
tailscale up --advertise-tags=tag:private-web
```

The device re-authenticates with the tag as its identity. Confirm the tag appears next to the device on the [Machines](https://console.tailscale.com/admin/machines) page of the admin console.

> Note:
>
> Tagging a device changes its identity from a user-owned device to a tagged device. If you tag a device you're currently logged into over Tailscale SSH or another tailnet service, make sure your grants still allow you to reach it before you disconnect.

Now that you have a tag, you can use it in a grant.

## Grant access to the web server

Add a [grants][docs-policy-syntax-grants] rule that gives group:web-users access to the tagged device. Serve handles HTTPS on port 443, so that's the only port the grant needs to allow.

1. Go to the [Visual editor](https://console.tailscale.com/admin/acls/visual) tab of the admin console.
2. Select General access rules, and then select Add rule.
3. For Source, select group:web-users.
4. For Destination, select tag:private-web.
5. For Port and protocol, enter 443 and select TCP.
6. (Optional) For Note, enter any note you'd like to keep for this grant.
7. Select Save grant.

The visual editor writes the following to your tailnet policy file:

```json
"grants": [
  {
    "src": ["group:web-users"],
    "dst": ["tag:private-web"],
    "ip": ["tcp:443"]
  }
]
```

This grant lets members of group:web-users connect to any device that has the tag tag:private-web on TCP port 443. If no other access rule provides access to this destination and port, users outside group:web-users cannot connect to the web server.

> Warning:
>
> Grants and ACLs are additive: adding this grant does not override an existing rule that provides broader access. For example, a rule that permits every user to reach all destinations on all ports still provides access to this server. Remove or narrow any other rules that provide access to tag:private-web on TCP port 443 if you want the restriction to take effect.

Now that you've updated your tailnet policy file, you can confirm that the policy restricts access.
