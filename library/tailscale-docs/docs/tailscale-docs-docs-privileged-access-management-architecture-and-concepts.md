---
title: "Tailscale PAM architecture and core concepts"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/privileged-access-management/architecture-and-concepts.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale PAM architecture and core concepts."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-privileged-access-management-architecture-and-concepts-2.md
---

# Tailscale PAM architecture and core concepts

> Source: https://tailscale.com/docs/privileged-access-management/architecture-and-concepts.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale PAM architecture and core concepts.

Last validated Aug 17, 2026

> Note: Tailscale PAM is currently in beta.

Designed for high availability and low latency, Tailscale PAM is part of the Tailscale platform, combining secure application access with Tailscale's globally distributed networking infrastructure. This gives you fast, secure access to resources in your Tailscale network from anywhere, without adding operational overhead.

The following sections describe the architecture and core concepts for Tailscale PAM.

## Services

Tailscale PAM services represent the resources in your Tailscale network that you make available to users. These can be any service that you need to securely expose, such as:

* HTTP/HTTPS
* SSH
* Databases, such as:
  * Amazon RDS
  * Elasticsearch
  * Google Cloud SQL
  * Microsoft SQL Server
  * MongoDB
  * MySQL
  * PostgreSQL
  * Snowflake
* Kubernetes
* Remote Desktop Protocol (RDP)
* Virtual Network Computing (VNC)
* Any TCP port

Tailscale PAM securely proxies user sessions to these PAM services and provides additional capabilities like credential injection and session recording/playback.

## Policies

Policies are key to managing access to your services. By default, no one has access to your services unless you explicitly grant it. Unlike traditional firewalls, which restrict access based on IP address and port number, Tailscale PAM lets you control access with more granular conditions such as:

* Who: The identity of the user.
* To what: The specific PAM services.
* From what: Device posture or MDM requirements.
* When: Always or by request.
* Where: IP addresses or countries.

This fine-grained control ensures that only authorized users can access your services under specific conditions.

Policies are managed in the [tailnet policy file][docs-tailnet-policy-file], which you can access in the [Access controls](https://console.tailscale.com/admin/acls) page of the Tailscale admin console.

## Sessions

A session represents the connection between a user and a service. This lets you track who accessed what resource, when, and from where. Each session log include details such as:

* User single sign-on identity.
* IP address.
* Geolocation.
* Device information.
* Connection time and duration.

Additionally, Tailscale PAM provides session recording, which means you can replay sessions for services like SSH, databases, Kubernetes, and HTTP/HTTPS, to review precisely what happened during a session. This is particularly useful for security audits or troubleshooting.

## Connectors

A Tailscale PAM connector acts as a bridge between your infrastructure and the Tailscale platform, serving as an [identity-aware][docs-tailscale-identity] application proxy. It handles critical functions like:

* Session termination: Securely terminates all client sessions.
* Policy enforcement: Evaluates policies in real-time to control access.
* Session recording: Captures session data for auditing and replay (SSH, database, HTTP/HTTPS).
* Secrets injection: Seamlessly injects credentials and authentication tokens.

A connector is deployed inside your infrastructure, ensuring that sensitive traffic remains private. Connections between clients and the connector are fully encrypted, meaning Tailscale PAM never sees your traffic. This gives you full control over your security while benefiting from the platform's ease of use.

## Tunnels

Tunnels are secure, encrypted connections between a Tailscale PAM connector and a user's device, enabling seamless access to private resources. Tunnels provide the following functions:

* Encryption: Tunnels use [WireGuard][xt-wireguard], a modern, high-performance VPN protocol, to create end-to-end encryption.
* Automated management: The Tailscale PAM platform automatically manages tunnel creation and orchestration, requiring no manual setup from the user.
* Seamless connectivity: Whether connecting to SSH, databases, Kubernetes, or internal web applications, tunnels provide secure, low-latency access without exposing services to the internet.
