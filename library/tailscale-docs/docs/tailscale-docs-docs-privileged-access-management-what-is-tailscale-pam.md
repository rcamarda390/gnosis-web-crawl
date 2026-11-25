---
title: "What is Tailscale PAM?"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/privileged-access-management/what-is-tailscale-pam.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use What is Tailscale PAM?."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-privileged-access-management-what-is-tailscale-pam-2.md
---

# What is Tailscale PAM?

> Source: https://tailscale.com/docs/privileged-access-management/what-is-tailscale-pam.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use What is Tailscale PAM?.

Last validated Aug 17, 2026

> Note: Tailscale PAM is currently in beta.

Organizations struggle to answer two questions about their modern infrastructure: *Who has access to what?* and *What did they do?* Traditional Privileged Access Management (PAM) solutions tried to solve this with credential vaulting, password rotation, and activity recording. Modern infrastructure makes that model increasingly untenable: cloud, Kubernetes, databases, ephemeral developer environments, AI agents, and CI/CD all create privileged pathways that are not just "admin passwords in a vault".

Tailscale PAM is a next-generation PAM solution that provides application-aware access to your critical resources in your Tailscale network (known as a tailnet). It provides secure access to Linux servers, databases, Kubernetes clusters, and more. Tailscale PAM eliminates the risks of shared and static credentials. It governs privileged sessions at the moment access happens, with complete session auditing and session recording, where applicable.

Tailscale PAM uses the same [identity layer][docs-tailscale-identity] and underlying [WireGuard][docs-wireguard] encryption protocol as Tailscale, because it is built on the Tailscale platform. You don't need to add new identity providers or passwords to manage privileged pathways to resources in your tailnet.

## Use cases

Tailscale PAM addresses common challenges organizations face when providing privileged access.

* Eliminating static and shared credentials:

  Distributing credentials to developers and admins creates security risks and an administrative burden. Credentials get shared insecurely, persisted without password rotation, or forgotten when employees leave.

  Tailscale PAM eliminates shared credentials. User identity comes from Tailscale's identity layer, which automatically identifies users based on their device and Tailscale login, with continuous authentication and authorization on every connection.

* Preventing long-standing and overly broad privilege:

  In many organizations, developers and admins accumulate broad, persistent access "just in case". This is a security risk and violates the [principle of least privilege][ln-polp].

  Tailscale PAM enables just-in-time, scoped, and time-bound access. Access is granted when needed, for the right user, to the right resource, and under the right policy.

* Making network access application-aware:

  Legacy access controls are often based on IP address, making it difficult to secure access to an application. IP-based access to a resource like a server is too broad for many modern workloads. There is no need to provide complete server access if a user only needs to access an SSH session, query a database, or use Kubernetes resources.

  Tailscale PAM lets you manage application-aware access. Instead of asking *Can this IP address reach this server?*, Tailscale PAM asks *Can this person run this SSH command, query this database, or interact with this Kubernetes resource?* This granular control reduces your attack surface and ensures only authorized users have access to sensitive data.

* Providing auditability and session evidence:

## Use cases (cont. 1)

  Security teams, auditors, and incident responders need to know not just that someone connected, but what they did. Without an adequate audit system, they often cannot prove what happened or quickly detect bad changes. They might also be unable to satisfy auditors or meet compliance goals.

  Tailscale PAM provides [session logs][docs-session-logs], recordings, approvals, and traceability so privileged activity is reviewable after the fact.

* Preventing brittle access patterns:

  Organizations rely on hybrid and distributed infrastructure. Disparate access mechanisms for different types of infrastructure increase complexity, reduce efficiency, and can lead to security risks.

  Tailscale PAM provides privileged access to cloud, on-premises, hybrid environments, private infrastructure, and browser-based workflows, all from a single platform.
