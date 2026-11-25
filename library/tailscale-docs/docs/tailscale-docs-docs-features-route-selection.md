---
title: "Route selection"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/route-selection.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Route selection."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-route-selection-2.md
---

# Route selection

> Source: https://tailscale.com/docs/features/route-selection.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route selection.

Last validated Oct 7, 2026

Route selection controls how Tailscale chooses among overlapping connectors in your tailnet:

* [Subnet routers][docs-subnets] advertising the same route prefixes.
* [App connectors][docs-app-connectors] configured for the same apps.
* [Exit nodes][docs-recommended-exit-nodes] available to a client.
* Hosts for the same [Tailscale Service][docs-tailscale-services].

The setting applies to the whole tailnet. Connectors must meet your access control and approval requirements to be visible to clients.

## Compare route selection options

| Option                                       | When to use it                                                                      | Availability                                                            |
| -------------------------------------------- | ----------------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| active-passive failover                  | Use one primary connector and keep others as standbys.                              | Default on all plans.                                                   |
| regional routing                         | Distribute clients across connectors in their selected DERP region.                 | Premium and Enterprise.                                                 |
| regional routing with in-region failover | Use one primary connector in each DERP region and keep others as standbys.          | Premium and Enterprise, with support enablement.                        |
| [MagicRoute][docs-magicroute]            | Select a connector or Service host by priority score. Supports custom DERP servers. | Beta for Premium and Enterprise tailnets eligible for regional routing. |

## Active-passive failover

Active-passive failover selects the eligible connector that joined the tailnet first. If that connector goes offline, Tailscale selects the next eligible connector in oldest-first order.

When you use [tailscale down][docs-tailscale-cli-down] on the primary connector, failover can take about 15 seconds. Failover can take longer after a network partition or if you disable a network interface another way. For setup instructions, refer to [Set up high availability][docs-ha].

## Regional routing

Regional routing groups connectors by Tailscale [DERP region][docs-derp]. Tailscale selects a region using client-reported latency measurements to DERP servers. Clients periodically re-evaluate the region. If a region has no available connectors, Tailscale uses another region.

Each client has a stable pseudorandom order of preference for connectors in the region. If its preferred connector becomes unavailable, it uses the next one. Distribution is best effort.

This option is incompatible with [custom DERP servers][docs-custom-derp].

## Regional routing with in-region failover

This option selects a region using regional routing, then uses oldest-first failover among connectors in that region. Contact [Tailscale Support][co-support] or your account team to enable it.

This option is incompatible with [custom DERP servers][docs-custom-derp].

## MagicRoute beta

> Note: MagicRoute is currently in beta.

MagicRoute selects a connector or Service host for each client using a priority score. It supports custom DERP servers and does not group candidates by DERP region. Existing regional routing customers must opt in. For compatibility, exit node recommendations, and limitations, refer to [MagicRoute][docs-magicroute].
