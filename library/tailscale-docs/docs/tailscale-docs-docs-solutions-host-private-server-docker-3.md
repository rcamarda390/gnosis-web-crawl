---
title: "Host a private web server with Docker: Step 4: Access the server from your tailnet"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/host-private-server-docker.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Host a private web server with Docker: Step 4: Access the server from your tailnet."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-host-private-server-docker.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-host-private-server-docker-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-host-private-server-docker-4.md
---

# Host a private web server with Docker

> Source: https://tailscale.com/docs/solutions/host-private-server-docker.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Host a private web server with Docker: Step 4: Access the server from your tailnet.

## Step 4: Access the server from your tailnet

On your second device, confirm Tailscale is running and connected to the same tailnet. Then open a browser and visit the URL that Serve printed:

https://<machine-name>.<tailnet-name>.ts.net

Replace <machine-name> with the name of the machine that is running Tailscale Serve and <tailnet-name> with your [tailnet name][docs-tailnet-name].

If you set a path instead of the root when you called tailscale serve, append the path to the URL. For example, if you set the path /app, use the following URL:

https://<machine-name>.<tailnet-name>.ts.net/app

The nginx welcome page, or your own application, loads over HTTPS with a valid certificate, with no browser warning and no port number in the URL. The first load can take some time because of the TLS certificate request process on the first request. This happens only once. Subsequent certificate renewals are handled in the background.

To confirm the server really is private, disable Tailscale on the second device with the [tailscale down][docs-tailscale-down] command or through the client UI, and load the URL again. The request should fail because the second device can no longer reach the server over Tailscale. Re-enable Tailscale with [tailscale up][docs-tailscale-up] when you're done confirming that the server is private.

Now that you've verified you can reach the web server in your tailnet, further restrict who can access it.

## Step 5: (Optional) Restrict who can reach the server

With the default policy that permits all tailnet traffic, Serve makes the application available to every device in your tailnet. [Access control rules][docs-access-control] apply to Serve just like any other service, so if only part of your tailnet should reach the application, you can narrow access in your [tailnet policy file][docs-tailnet-policy-file].

You need to make the following updates to your tailnet policy file:

* Create a Tailscale group for the people who should reach the web server.
* Create a tag to identify the device hosting the web server, so the rule survives rebuilding or replacing the host.
* Create a grant that gives that group access to the tagged device on the port Serve listens on.

You need to be an [Owner, Admin, or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) to edit a tailnet policy file.

## Create a group for your web server users

Tailscale [groups][docs-syntax-groups] let you create groups of users, which you can use in access rules instead of listing each user explicitly. Create a group named web-users so that you can grant access to everyone who needs the application in one place.

1. Go to the [Visual editor](https://console.tailscale.com/admin/acls/visual) tab of the admin console.
2. Select Groups, and then select Create group.
3. For Group name, enter web-users.
4. For Members, select yourself from the dropdown list, along with anyone else who should reach the web server.
5. (Optional) For Note, enter any note you'd like to keep for this group.
6. Select Save group.

The visual editor writes the following to your tailnet policy file:

```json
"groups": {
  "group:web-users": ["alice@example.com", "bob@example.com"]
}
```

Now that you have the web-users group, you can create a tag for the device hosting the web server.
