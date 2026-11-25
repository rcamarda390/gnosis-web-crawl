---
title: "Connect devices outside your tailnet: Step 3: Activate the endpoint"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/connect-outside-tailnet.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Connect devices outside your tailnet: Step 3: Activate the endpoint."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-connect-outside-tailnet.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-connect-outside-tailnet-3.md
---

# Connect devices outside your tailnet

> Source: https://tailscale.com/docs/aperture/connect-outside-tailnet.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Connect devices outside your tailnet: Step 3: Activate the endpoint.

## Step 3: Activate the endpoint

1. Complete the connection started when you selected the bridge.

   The first activation opens a Tailscale authentication URL in your browser and displays it at the bottom of the connection screen. If the browser does not open, press CTRL+Y to copy the URL and open it yourself. Authenticate the node, then approve the device in the [Machines](https://console.tailscale.com/admin/machines) page of the admin console for the tailnet hosting Aperture if your tailnet requires device approval.

2. After the connection check passes, select a coding agent from the main menu.

   The Aperture CLI starts the agent with the bridge proxy as its base URL.

For more detail on how bridges work, refer to [bridges][docs-aperture-cli-bridges].

## Connect using ts-unplug

ts-unplug creates a lightweight tailnet node and opens a local port that forwards traffic to Aperture. Unlike an Aperture CLI bridge, the port is one you choose and stays fixed, so any tool on the device can use it as a base URL.

> Note:
>
> The ts-plug and ts-unplug tools are under active development. Refer to the [ts-plug repository][xt-gh-ts-plug] for the latest status and release information.

## Prerequisites

Before you begin, confirm you have the following:

* Go toolchain. ts-unplug is built from source. Install [Go][xt-go-install] 1.21 or later.
* Git. Required to clone the [ts-plug repository][xt-gh-ts-plug].
* The FQDN of your Aperture gateway. By default, this is <aperture-hostname>.<tailnet-name>.ts.net. Find your tailnet DNS name in the [DNS](https://console.tailscale.com/admin/dns) page of the admin console.
* Permission to approve devices. You must be an [Owner, Admin, or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) to approve the ts-unplug node in the admin console, unless you use an [auth key][docs-auth-keys] to authenticate automatically.

## Step 1: Build ts-unplug

Clone the [ts-plug repository][xt-gh-ts-plug] and build ts-unplug:

```shell
git clone https://github.com/tailscale/ts-plug.git
cd ts-plug
make ts-unplug
```

This creates the binary at ./build/ts-unplug.

## Step 2: Start ts-unplug

Run ts-unplug and point it at your Aperture gateway. Replace <tailnet-name> with your tailnet DNS name and choose a local port:

```shell
./build/ts-unplug -dir ./state -port 8080 <aperture-hostname>.<tailnet-name>.ts.net
```

On the first run, ts-unplug prints a URL to authenticate the new node. Open the URL in a browser to complete authentication.

## Step 3: Approve the device

Approve the new device in the [Machines](https://console.tailscale.com/admin/machines) page of the admin console for the tailnet hosting Aperture.

After approval, ts-unplug displays HTTP proxy listening and you can access Aperture at http://localhost:8080.

## Step 4: Verify the connection

After ts-unplug is running, confirm the connection works by sending a test request:

```shell
curl -s http://localhost:8080/v1/messages \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-5-5",
    "max_tokens": 25,
    "messages": [{"role": "user", "content": "respond with: hello"}]
  }'
```

If the request succeeds, open Sessions at http://localhost:8080/sessions to find the request in your personal history.

## Next steps

* Configure tools to use the ts-unplug proxy

  After you confirm the connection works, configure your tools to use http://localhost:<port> as the base URL for API requests. For tool-specific configuration, refer to [set up LLM clients][docs-use-your-tools] and replace http://<aperture-hostname> with http://localhost:<port> in any configuration example. Agents launched by the Aperture CLI are configured automatically and need no changes.

* Manage your instances

  Stop the proxy when it's not in use, remove devices from your tailnet when they're no longer needed, and run multiple ts-unplug instances with separate state directories if multiple users need access. To remove a bridge, refer to [delete a bridge][docs-aperture-cli-bridge-delete].
