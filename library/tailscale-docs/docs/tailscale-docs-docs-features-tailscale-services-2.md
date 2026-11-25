---
title: "Tailscale Services: Step 2: Configure a Service host"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-services.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale Services: Step 2: Configure a Service host."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-services.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-services-3.md
---

# Tailscale Services

> Source: https://tailscale.com/docs/features/tailscale-services.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale Services: Step 2: Configure a Service host.

## Step 2: Configure a Service host

A Service host is a Tailscale device that runs the Tailscale client and advertises one or more endpoints for a specific Tailscale Service. The host handles incoming connections to the Service and routes them to the appropriate resource. Hosts can advertise both local and remote resources.

> Warning:
>
> Any device you want to use as a Service host must use a [tag-based identity][docs-tags]. You cannot use a device authenticated with a user account as a Service host.

> Tip:
>
> Make sure to start the resource on a device in a tailnet that you want to expose as a Tailscale Service. This resource can be a web server, database, or any other service that you want to make available through Tailscale.
>
> For example, you might start a basic web server using Node.js and the [http-server package][xt-http-server] that listens on port 8080:
>
> ```shell
> # Install globally
> npm install -g http-server
>
> # Then start a basic web server
> http-server -p 8080
> ```
>
> This example starts a basic web server that serves static files from the current directory on port 8080.
>
> After you have your resource running and listening for connections, you can configure it as a Service host.

You can configure a Service host using either the tailscale serve CLI command or using a [Service configuration file][docs-tailscale-services-configuration-file].

Tailscale recommends using the CLI method because it automatically handles both configuration and advertisement, while the configuration file method gives you control over these as separate steps.

1. Run the tailscale serve command with the --service flag followed by the service name, the protocol, the port number, and the destination:

   ```shell
   tailscale serve --service=svc:web-server --https=443 127.0.0.1:8080
   ```

   The command returns output similar to the following:

## Step 2: Configure a Service host (cont. 1)

   ```shell
   This machine is configured as a service host for `svc:web-server`, but approval from an admin is required. Once approved, it will be available in your Tailnet as:

   https://web-server.<tailnet-name>.ts.net:443/
   |-- proxy http://127.0.0.1:8080
   ```

   > Note:
   >
   > When you configure and advertise an endpoint using the tailscale serve CLI command, it automatically uses background mode (which you would normally need to use the --bg flag for when using the tailscale serve command).

   This command configures and automatically advertises an endpoint for the resource. When you use the tailscale serve command with the HTTPS protocol, Tailscale automatically provisions a TLS certificate for your unique tailnet DNS name.

2. Run the tailscale serve status command to verify your configuration:

   ```shell
   tailscale serve status --json
   ```

> Note:
>
> Enable [regional routing][docs-route-selection] to use in-region load balancing for Tailscale Services.
>
> If you switch your tailnet to [MagicRoute][docs-magicroute], Tailscale selects among existing Service hosts using priority scoring instead of DERP-region grouping or active-passive failover. You do not need to recreate the Services or reconfigure their hosts.

## Step 3: Approve a Service host

If your tailnet has [auto-approval][docs-policy-syntax-auto-approvers] policies set up for the Service, the host is automatically approved. If not, an [Admin, Network admin, or Owner](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) must approve the host before it becomes active.

1. Open the [Services](https://console.tailscale.com/admin/services) page of the admin console.
2. Select the name of the Service you created earlier.
3. Locate the pending advertisements in the Service hosts section.
4. Select Approve.

After approval, the host becomes active and starts handling traffic for the Tailscale Service. Users in the tailnet can now connect to the Service using its MagicDNS name or IP addresses (provided they have the necessary access permissions).
