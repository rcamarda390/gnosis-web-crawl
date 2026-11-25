---
title: "Tailscale Services: Step 4: Access Tailscale Services from other devices"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-services.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale Services: Step 4: Access Tailscale Services from other devices."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-services.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-services-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-services-4.md
---

# Tailscale Services

> Source: https://tailscale.com/docs/features/tailscale-services.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale Services: Step 4: Access Tailscale Services from other devices.

## Step 4: Access Tailscale Services from other devices

After you configure and approve a Tailscale Service, you need to ensure that other devices in your tailnet can discover and use the routes to the advertised resources.

Tailscale clients version 1.94 and later no longer require enabling accept-routes to use Tailscale Services. This lets all clients leverage Tailscale Services by default while simultaneously not enabling accept-routes which can lead to route clashes.

> Note:
>
> Linux devices running Tailscale version 1.93 or earlier don't discover new routes to Tailscale Services by default. You must explicitly enable accepting routes using the --accept-routes flag with the [tailscale set][docs-tailscale-set] command:
>
> ```shell
> sudo tailscale set --accept-routes
> ```

## Common scenarios

This section covers common scenarios for managing Tailscale Service hosts, including draining a host, removing a host configuration, and updating a Service host configuration.

## Drain a host

When you need to take a Service host offline, you should first drain the host. Draining a host stops it from accepting new incoming connections while letting existing connections to close gracefully.

Use the tailscale serve drain command to stop the host from advertising itself for a service (svc:<service-name>):

```shell
tailscale serve drain svc:<service-name>
```

After you run the tailscale serve drain command, all associated endpoints on the host stop accepting new incoming connections. However, any ongoing connections remain alive until they close normally.

After all connections close gracefully, you can safely remove all relevant endpoint configurations.

## Remove a host configuration

> Danger:
>
> Do not remove an endpoint configuration before draining it. Doing so abruptly ends all connections to the advertised resource.

After draining the endpoint for a resource, you can remove its configuration using one of three ways: remove a specific endpoint (for a single protocol:port endpoint mapping), remove the entire host configuration, or reset the configuration file. The best method depends on how much of the configuration file you want to preserve.

> Tip:
>
> You can check your Service configuration file at any point using the tailscale serve status command.
>
> ```shell
> tailscale serve status -json
> ```

#### Remove an endpoint

If you configured multiple endpoints for a single resource using different port numbers or protocols, you can use the off argument to remove only a specific endpoint mapping. To remove a specific endpoint mapping for a resource for a specific port number, re-run the original tailscale serve command (that you used to configure the endpoint) with the off argument. You must run the command with the same values and flags as you did to set up the endpoint.

```shell
tailscale serve --service="svc:<service-name>" --https=<port> <additional-flags> off
```

Adding the off argument at the end of the command you used to advertise the endpoint with the same flag removes the endpoint configured for a port. For example, have an endpoint for web-server on HTTPS port 443 and an endpoint for web-server on HTTP ports 80 and 3000 and you need to remove the endpoint for HTTPS port 443:

1. Run this command to disable its configuration for only HTTPS port 443:

   ```shell
   tailscale serve --service="svc:web-server" --https=443 off
   ```

2. Then, re-advertise with only HTTP port 80:

   ```shell
   tailscale serve advertise svc:web-server
   ```
