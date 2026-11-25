---
title: "Visual policy editor reference"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/visual-editor.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Visual policy editor reference."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-visual-editor-2.md
---

# Visual policy editor reference

> Source: https://tailscale.com/docs/reference/visual-editor.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Visual policy editor reference.

Last validated Dec 2, 2025

The [Tailscale visual policy editor][docs-visual-editor] gives you an interactive graphical interface for managing access control policies in a Tailscale network (known as a tailnet). This reference documents all interface elements, forms, controls, and their associated help information to help you effectively use the visual editor. For a comprehensive understanding of the underlying policy syntax, refer to [Tailscale's policy syntax documentation][docs-policy-syntax].

> Tip:
>
> Refer to the [targets documentation][docs-targets] for detailed information about available targets for sources, destinations, and other fields.

## General access rules

General access rules tab with two rules: first allows all users and devices to access all destinations on all ports, second restricts tag:unraid access on all ports.

General access rules control network-level and application-level access between devices in your tailnet using [grants syntax][docs-grants]. These rules determine which sources can connect to which destinations on specified ports and protocols. The visual editor translates these rules into the underlying grant structure in your tailnet policy file.

The visual editor uses grants syntax on the backend. This means that if you create an access control policy using the ACL syntax in the JSON editor, it automatically converts to grants syntax when you edit the policy using the visual editor. Grants syntax supports all the same capabilities as ACL syntax with additional features like [route filtering][docs-via] and [app capabilities][docs-grants-app-capabilities]. Refer to [grants versus ACLs][docs-grants-vs-acls] for more information.

Each general access rule uses grants syntax, which consists of three main components: sources, destinations, and network restrictions. Grants also support additional components like the via field and app capabilities for more advanced access control scenarios. For a complete overview of grants syntax, refer to the [grants syntax reference][docs-grants-syntax].

The rules table displays all configured access rules with their sources, destinations, and network restrictions. The  menu for each rule lets you edit and delete operations. For examples of common access patterns, refer to the [grant examples][docs-grant-examples].

## Add a general access rule

Add general access rule form with fields for source, destination, and network restrictions (ports and protocols).

\[Missing snippet: general\_access\_rules\_add.mdx]

## Edit a general access rule

\[Missing snippet: general\_access\_rules\_edit.mdx]

## Delete a general access rule

\[Missing snippet: general\_access\_rules\_delete.mdx]

## Tailscale SSH

Tailscale SSH tab showing two SSH rules: first allows autogroup:member to access autogroup:self as autogroup:nonroot and root, second allows autogroup:member to access autogroup:self as sally, autogroup:nonroot, and root with 1m0s check mode.

[Tailscale SSH rules][docs-tailscale-ssh] control SSH access to devices in your tailnet. These rules work alongside general access rules to provide secure SSH connectivity without managing SSH keys. The SSH implementation leverages your existing identity provider for authentication, eliminating the traditional complexity of SSH key distribution and rotation.

SSH rules extend basic network access with SSH-specific controls that enhance security and ease of management. Understanding these components helps you create SSH policies that balance security with usability.

The Source field identifies who can start SSH connections. These typically include users or groups from your identity provider. The Destination field specifies which devices accept SSH connections, often identified by tags like tag:server or tag:bastion.

Destination [users][docs-policy-syntax-users] define which user accounts are accessible on the destination. You might specify autogroup:nonroot to prevent root access or use email-based matching to map identity provider users to local accounts. Check mode determines whether to require periodic re-authentication, adding an extra security layer for sensitive connections.
