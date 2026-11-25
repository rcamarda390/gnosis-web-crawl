---
title: "Tailscale PAM"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/privileged-access-management.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale PAM."
relates_to:
---

# Tailscale PAM

> Source: https://tailscale.com/docs/privileged-access-management.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale PAM.

Last validated Aug 17, 2026

> Note: Tailscale PAM is currently in beta.

Tailscale PAM is a next-generation Privileged Access Management (PAM) solution that provides application-aware access to resources in your Tailscale network. Tailscale PAM uses [Tailscale's identity layer][docs-tailscale-identity] to provide secure access to Linux servers, databases, Kubernetes clusters, and more. It governs privileged sessions at the moment access happens, with complete session auditing and session recording, where applicable.

Explore the following topics to understand what Tailscale PAM does and how to get started with governing privileged access to resources in your tailnet.

[What is Tailscale PAM?](by-subject/tailscale-docs/docs/tailscale-docs-docs-privileged-access-management-what-is-tailscale-pam.md) — Tailscale PAM provides privileged and auditable access to resources like Linux servers, databases, and Kubernetes clusters in your Tailscale network.

[Tailscale PAM architecture and core concepts](by-subject/tailscale-docs/docs/tailscale-docs-docs-privileged-access-management-architecture-and-concepts.md) — Get an overview of the Tailscale PAM architecture and core concepts.

[Get started with Tailscale PAM](by-subject/tailscale-docs/docs/tailscale-docs-docs-privileged-access-management-get-started.md) — Sign up for Tailscale PAM and use it to provide privileged access to resources in your Tailscale network.

[Tailscale PAM how-to guides](by-subject/tailscale-docs/docs/tailscale-docs-docs-privileged-access-management-how-to.md) — Step-by-step guides for configuring Tailscale PAM to provide privileged access to your services.

[docs-tailscale-identity]: /docs/concepts/tailscale-identity
