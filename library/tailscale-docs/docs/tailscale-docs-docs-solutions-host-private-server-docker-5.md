---
title: "Host a private web server with Docker: Confirm the restriction works"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/host-private-server-docker.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Host a private web server with Docker: Confirm the restriction works."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-host-private-server-docker.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-host-private-server-docker-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-host-private-server-docker-6.md
---

# Host a private web server with Docker

> Source: https://tailscale.com/docs/solutions/host-private-server-docker.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Host a private web server with Docker: Confirm the restriction works.

## Confirm the restriction works

Test the grant from a device in your tailnet that belongs to a user who is not in group:web-users. Loading https://<machine-name>.<tailnet-name>.ts.net from that device should fail to connect, while the same URL still loads for members of the group.

To catch future policy changes that unintentionally grant access, add an [access rule test][docs-policy-tests] that asserts that a user outside the group cannot reach tag:private-web on port 443. Tests run every time the policy file is saved. Unlike the browser check above, this test evaluates the policy rather than live connectivity.

Recall that the group group:web-users contains users alice@example.com and bob@example.com. The following test asserts that eve@example.com, a tailnet user outside the group, is denied access to tag:private-web:443:

```json
"tests": [
  {
    "src": "eve@example.com",
    "deny": ["tag:private-web:443"]
  }
]
```

Refer to [Grants][docs-grants] for the full grant syntax and [Access control][docs-access-control] for how Tailscale evaluates rules.

## Manage key expiry for the web server

Tailscale device keys expire after a configurable period. When the key for a user-owned device expires, the device must reauthenticate before it can reconnect to the tailnet. For a server that should remain continuously reachable, this can cause an unexpected interruption.

If you tagged and authenticated the device in Step 5, you don't need to do anything: [key expiry is disabled by default][docs-tags-key-expiry] for tagged devices. If you skipped the tag and the device is still user-owned, go to the [Machines](https://console.tailscale.com/admin/machines) page of the admin console, select the  icon next to the device, then select Disable key expiry.

> Warning:
>
> Disabling key expiry removes the periodic reauthentication requirement. If the device or its key is compromised, expiry will no longer limit how long that access can continue. Only disable expiry for trusted devices, and revoke the key immediately if the device is compromised, lost, or replaced. For more information, refer to [Key expiry][docs-key-expiry].

## Turn off Serve

When you no longer want to share the application, turn off the proxy:

```shell
tailscale serve --https=443 off
```

To clear every Serve configuration on the device at once, run [tailscale serve reset][docs-serve-reset]. This stops serving all ports at once.

## Stop the container

Stopping the container itself is a separate step.

If you started the container by using docker run, run:

```shell
docker stop private-web
```

If you started the container by using docker compose up, run:

```shell
docker compose down
```

## Conclusion

In this guide, you set up a web server using Docker and made it reachable over HTTPS from your tailnet. If you completed Step 5, access is restricted to a specific group of users.

The same pattern works for any containerized web application: bind the container's published port to 127.0.0.1, point Serve at that port, and use grants to restrict access to the intended users. To host several applications on one device, give each container a different local port and share them on separate paths with --set-path.

If you want to make one of these applications available publicly over the internet rather than only within your tailnet, use [Tailscale Funnel][docs-tailscale-funnel].

For more ways to use Serve, refer to [Tailscale Serve examples][docs-serve-examples]. To lock down the host itself so that all access arrives over Tailscale, read the guide on [securing an Ubuntu server with ufw][docs-secure-server-ubuntu].
