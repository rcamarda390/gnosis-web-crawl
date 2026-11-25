---
title: "Tailscale Services: Remove a host configuration (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-services.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale Services: Remove a host configuration (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-services.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-services-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-services-5.md
---

# Tailscale Services

> Source: https://tailscale.com/docs/features/tailscale-services.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale Services: Remove a host configuration (cont. 1).

## Remove a host configuration (cont. 1)

> Note:
>
> Here's a more complete example of removing an endpoint:
>
> ```shell
> # Run tailscale up <...>
> # Set up a few L7 endpoints:
>
> tailscale serve --service="svc:web-server" --https=443 8080
> tailscale serve --service="svc:web-server" --https=443 --set-path /mt2 8081
> tailscale serve --service="svc:web-server" --http=80 3000
>
> # When you want to modify config, drain it first.
>
> tailscale serve drain svc:web-server
>
> # Wait until all connections close.
>
> # To only remove the endpoint configuration for the /mt2 path on port 443:
>
> tailscale serve --service="svc:web-server" --https=443 --set-path /mt2 off
>
> # Then, advertise it again and it will only create one endpoint on HTTPS port 443
>
> tailscale serve advertise svc:web-server
>
> # To remove the endpoint configuration for HTTPS port 443:
>
> tailscale serve --service="svc:web-server" --https=443 off
> # You will see a prompt asking you to confirm
> # After you confirm, it removes all configured endpoints on port 443 but preserves other port configured for the same service resource.
> # Advertise the service again without the removed HTTPS port:
>
> tailscale serve advertise svc:web-server
> ```

#### Remove all endpoint mappings for a Service

To remove the configuration for a specific Service (which can have one or more endpoints), use the tailscale serve clear command.

```shell
tailscale serve clear svc:<service-name>
```

This removes all endpoint configurations for the Service from service configuration file.

## Remove a host configuration (cont. 2)

> Note:
>
> Here's a more complete example of removing all endpoint configurations for a resource:
>
> ```shell
> # Run tailscale up <...>
> # Set up a few L7 endpoints:
>
> tailscale serve --service="svc:web-server" --https=443 8080
> tailscale serve --service="svc:web-server" --https=443 --set-path /mt2 8081
> tailscale serve --service="svc:web-server" --http=80 3000
>
> # When you want to modify config, drain it first:
>
> tailscale serve drain svc:web-server
>
> # Wait until all connections close.
>
> # Remove the configuration for svc:web-server:
>
> tailscale serve clear svc:web-server
> ```

#### Remove all Service configurations

To reset the entire configuration file (removing all configured Service configurations), use the tailscale serve reset command.

```shell
tailscale serve reset
```

This removes all configured endpoints from the Services configuration file.
