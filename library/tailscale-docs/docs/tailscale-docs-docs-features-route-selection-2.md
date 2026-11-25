---
title: "Route selection: Route selection use cases"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/route-selection.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Route selection: Route selection use cases."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-route-selection.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-route-selection-3.md
---

# Route selection

> Source: https://tailscale.com/docs/features/route-selection.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route selection: Route selection use cases.

## Route selection use cases

Regional routing and MagicRoute can select among overlapping connectors in these deployments.

### Connect remote employees to transit backbones

If you use a cloud provider's transit backbone, deploy subnet routers at multiple points of presence. Regional routing or MagicRoute selects a router for each client to access the backbone.

### Connect to a globally replicated application or VPC

For an application in two cloud regions, deploy a subnet router in each region advertising the same route prefix. Regional routing or MagicRoute selects a router for each client. Both options can also select among eligible [Tailscale Service hosts][docs-tailscale-services].

### Connect a global workforce to a SaaS app

If your apps return location-dependent DNS results, deploy app connectors in different geographic locations. Regional routing or MagicRoute selects among eligible app connectors. For setup guidance, refer to [Best practices for using app connectors][docs-app-connectors-best-practices].

## Prerequisites

Set up the connectors you want to use:

* Subnet routers: Deploy multiple subnet routers that advertise the same approved route prefixes.
* App connectors: [Configure multiple connectors][docs-app-connector-ha] for the same apps.

### Route eligibility and prefix matching

Subnet routers must advertise identical route prefixes to provide failover. Tailscale uses longest-prefix matching when routes overlap. If every subnet router for a more-specific prefix goes offline, Tailscale does not fall back to a broader prefix. Refer to [Troubleshoot overlapping subnet route failover][docs-overlapping-routes] for examples.

If you use [via in grants][docs-via], route selection chooses only among subnet routers eligible for the user and traffic.

## Change the route selection option

You can change the route selection option in the admin console or with the API. The setting applies to the whole tailnet.

## Use the admin console

You must be an [Owner, Admin, or IT admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) to change this setting.

The admin console offers active-passive failover, regional routing, and MagicRoute, depending on your plan. After support enablement, regional routing with in-region failover is also available in the admin console.

1. Open the [General](https://console.tailscale.com/admin/settings/general) page of the admin console.
2. In Route selection, select an available option, such as MagicRoute.
3. Select the save button.
4. After the success notification, reload the page to confirm your selection. Then [check routing from your clients][ar-verify].
