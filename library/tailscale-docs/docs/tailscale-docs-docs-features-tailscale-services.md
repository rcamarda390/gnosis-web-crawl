---
title: "Tailscale Services"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-services.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale Services."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-services-2.md
---

# Tailscale Services

> Source: https://tailscale.com/docs/features/tailscale-services.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale Services.

Last validated Oct 7, 2026

Tailscale Services lets you publish internal resources (like databases or web servers) as named services in your Tailscale network, known as a tailnet.

Instead of connecting to specific devices, users connect to Tailscale Services using stable [MagicDNS][docs-magicdns] names while Tailscale automatically routes traffic to available hosts across your infrastructure.

A Service keeps the same address when you move it to another host, add redundant hosts, or deploy it across regions. You can also configure access controls, approval workflows, and endpoint types for different network layers.

Tailscale Services increases reliability, leverages Tailscale's access-controlled routing, and provides a centralized way to manage all internal resources available in your Tailscale network. You can focus on maintaining your applications while Tailscale handles the networking complexity.

## Use cases

You can use Tailscale Services in a variety of scenarios to securely expose internal resources within your tailnet in a way that decouples them from the devices hosting them. For example:

* Developer workflows and internal tooling: Make any internal application or developer resource highly available, horizontally scalable, and secure without complex load balancer configurations.
* Database connectivity: Connect securely to database clusters (PostgreSQL, MySQL, RDS) with simplified connection scaling and identity-based access controls.
* Cluster meshes: Enable cross-cluster or hybrid-cloud connectivity between any compute resources like EC2 instances, Kubernetes services, or containers.
* Version-controlled applications: Generate stable hostnames for frequently updated, version-controlled, or ephemeral resources that persist across deployments.
* IoT integrations: Stream device logs and telemetry securely to SIEM or logging services without exposing IoT devices to the public internet.
* Internal APIs and webhooks: Expose internal APIs securely without public domains or complex mTLS configurations while maintaining granular access control.

## Prerequisites

To get started with Tailscale Services, you must have:

* An active tailnet.
* One or more devices running Tailscale v1.86.0 or later, or an [unstable][docs-install-unstable] v1.87.x release.
* [Owner, Admin, or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) account permissions.
* An internal resource running on a device in a tailnet that you want to expose as a Tailscale Service. The device hosting the resource must use a [tag-based][docs-tags] identity.

## Get started

To get started with Tailscale Services, you need to define a Service through the admin console, configure an endpoint on a device (the host) in a tailnet, then advertise the endpoint.

## Step 1: Define a Tailscale Service

You define a Tailscale Service using the admin console. Each Tailscale Service consists of a MagicDNS name, a TailVIP (Tailscale Virtual IP address), a resource definition, and one or more back-end hosts.

1. Open the [Services](https://console.tailscale.com/admin/services) page of the admin console.
2. Select Advertise, and then select Define a Service.
3. Within the Define a Service dialog, provide a name and description for your Service.
4. Choose a port or set of endpoints your Service will advertise, including the tcp: transport protocol prefix (for example, tcp:443). Currently, TCP is the only supported transport protocol. Alternatively, enter do-not-validate to skip endpoint validation.
5. (Optional) Provide the Service with an identity by adding one or more [tags][docs-tags].
6. Select Add service.

You have now defined the Service interface. Next, you need to configure a tailnet device as a Service host.
