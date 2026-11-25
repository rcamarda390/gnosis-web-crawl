---
title: "Tailscale identity"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/concepts/tailscale-identity.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale identity."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-concepts-tailscale-identity-2.md
---

# Tailscale identity

> Source: https://tailscale.com/docs/concepts/tailscale-identity.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale identity.

Last validated Feb 11, 2026

## Introduction

Identity is core to Tailscale as a platform and enables identity-aware connectivity for your Tailscale network (known as a tailnet). Identity ties users, devices, and traffic together so you can enforce access based on *who* and *what* is connecting.

*User identity* is a digital identity for an entity (such as a user or a process). An identity provider (IdP) authenticates the entity and establishes the user identity. Tailscale itself doesn't provide user identity. Instead, Tailscale delegates user authentication to [native][docs-sso-providers-native] or [custom OpenID Connect (OIDC)][docs-sso-custom-oidc] identity providers. Tailscale trusts the identity provider to authenticate the user identity.

Tailscale does however establish *node identity*. A node identity binds a user's identity to a specific device. So within Tailscale, a user has an identity, but a node also has an identity. As an example, user Amelie with email Amelie@example.com has a user identity provided by whichever IdP is configured for their email. When Amelie uses that email to log in to Tailscale on a laptop named Amelie-laptop, Tailscale relies on the IdP to verify the user identity. Tailscale then creates a node identity that ties the user identity to the Amelie-laptop device (the device itself, not the name of the device). The node identity is based on a cryptographic key pair. Tailscale uses the node identity when creating a tunnel between two nodes to ensure they know exactly who they are connecting to.

A tailnet is the collection of nodes which are allowed to connect, and with what access. Tailscale takes into account both the user identity and the node identity when determining what network access to grant.

## Introduction (cont. 1)

Traditional network security was often based on IP addresses with the assumption that an IP address represented a single device. However, on the modern internet, IP addresses are ephemeral. Instead, Tailscale's security model is based on user identity, tags, and node identity. (Tailscale does provide [stable IP addresses][docs-ip-and-dns-addresses] though.)

The following sections provide information about how Tailscale identity is used.

## Define access control

Each Tailscale connection is based on identity. You can define [access control][docs-access-control] policies at the network layer and application layer using [grants][docs-grants] based on this Tailscale identity. Grants reside in the [tailnet policy file][docs-tailnet policy file], which is a centralized human JSON (HuJSON) configuration file that stores parameters, policies, and settings for your tailnet.

A grant relies on a source (src) and destination (dst) that defines who can access what in your tailnet. Both fields accept a wide range of selectors that identify users, devices, groups, or IP address ranges.

You can specify sources using selectors like:

* Specific email addresses (Amelie@example.com) for individual users.
* [Groups][docs-targets-groups] (group:engineering) for user groups.
* [Tags][docs-tags] (tag:database) for device groups.
* Roles ([autogroup:admin][docs-targets-autogrouprole]) for administrative users.

Similarly, you can define destinations using the same types of [selectors][docs-targets], plus special selectors like [autogroup:internet][docs-targets-autogroups].

For more information, refer to [Grants][docs-grants].

## Use Tailscale identity for authentication into applications

[tsidp][docs-tsidp] is an OIDC and OAuth compliant identity provider server that integrates with your tailnet. tsidp lets you use Tailscale identities for authentication into applications that support OpenID Connect as well as authenticated Model Context Protocol (MCP) client / server connections.

As another example, features like [Tailscale Serve][docs-serve] surface identity information as [HTTP headers][docs-serve-identity-headers], so backends in your tailnet can identify which Tailscale user made a request.
