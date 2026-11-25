---
title: "Tailscale quickstart: Add devices"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/how-to/quickstart.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale quickstart: Add devices."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-quickstart.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-quickstart-3.md
---

# Tailscale quickstart

> Source: https://tailscale.com/docs/how-to/quickstart.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale quickstart: Add devices.

## Add devices

You can add more devices to your tailnet using one of the following methods:

* [Login](https://login.tailscale.com/login) to the tailnet from other devices using an existing user account.
* Add servers to a tailnet using a [tag][docs-tags] as the identity of the server, and provision the server using an [authentication key][docs-auth-keys]. For more information, refer to [Setting up a server on your Tailscale network][docs-set-up-servers].
* Incorporate your existing system policies such as mobile device management (MDM) to control device management. For more information, refer to [Integrate with an MDM solution][docs-mdm].

Tailscale automatically assigns each device on your network a [unique 100.x.y.z IP address][docs-ip-and-dns-addresses], to establish stable connections between machines no matter where they are in the world, even when they switch networks or are [behind a firewall][bl-how-nat-traversal-works].

For more about adding devices, refer to [Add a device][docs-device-add].

## Secure traffic using exit nodes

Keep your internet activity private on an untrusted network by designating devices in your tailnet as exit nodes, then configure your tailnet devices to use those exit nodes.

* For details on how to quickly configure and use exit nodes, refer to [Use exit nodes][docs-quick-guide-exit-nodes].
* For more in-depth information about exit nodes, refer to the main [Exit nodes][docs-exit-nodes] topic.

## Route traffic using subnets

You can provide tailnet access to existing resources in your network using a subnet router. This can be useful if you need to access devices on which the Tailscale client cannot be installed, such as printers.

* For details on how to quickly configure and use a subnet router, refer to [Configure a subnet router][docs-quick-guide-subnets].
* For more in-depth information about subnet routers, refer to the main [Subnet routers][docs-subnets] topic.

## Manage permissions with access control policies

You can define your own custom permission for the users and devices in your tailnet, using [access control policies][docs-access-control] (such as [ACLs][docs-acls] or [grants][docs-grants]). These permissions are configured in the tailnet policy file, which is located on the [Access controls](https://console.tailscale.com/admin/acls) page of the admin console.

## Monitor and log traffic

You can monitor and log tailnet activity such as network traffic, client activity, tailnet configuration changes, and SSH session recordings.

For more information, refer to [Logging, auditing, and streaming][docs-log-mesh-traffic].

## Use cases

Need some inspiration? Tailscale can be used for a wide variety of users and environments. This section provides guidance for some common scenarios that you may want to use in your tailnet.

## Developers

* Interact with tailnet resources from Visual Studio Code using our [Visual Studio Code extension][docs-vscode-extension].
* Deploy, scale, and manage containerized applications such as [Kubernetes][docs-kubernetes], [Docker][docs-docker], and [Proxmox][docs-proxmox].
* [Connect to serverless apps][docs-serverless] such as AWS App Runner, AWS Lambda, Google Cloud Run, and Heroku.
* [Connect to cloud services][docs-cloud-server] such as AWS, Azure, Google Compute Engine, Hetzner, and Oracle Cloud.
* Share local services on your machine such as web applications, accessible only from your tailnet using [Tailscale Serve][docs-serve] or share publicly over the internet using [Tailscale Funnel][docs-funnel].
* [Share prototype servers][docs-local-team-server] with other colleagues without needing to modify firewall settings.
