---
title: "Tailscale PAM architecture and core concepts: Users, group, and identity providers"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/privileged-access-management/architecture-and-concepts.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale PAM architecture and core concepts: Users, group, and identity providers."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-privileged-access-management-architecture-and-concepts.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-privileged-access-management-architecture-and-concepts-3.md
---

# Tailscale PAM architecture and core concepts

> Source: https://tailscale.com/docs/privileged-access-management/architecture-and-concepts.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale PAM architecture and core concepts: Users, group, and identity providers.

## Users, group, and identity providers

Tailscale PAM uses [Tailscale identity][docs-tailscale-identity] as the source of truth. The users and groups in your tailnet are synchronized with Tailscale PAM automatically.

## How Tailscale roles map to Tailscale PAM roles

During synchronization, each user's [Tailscale role][docs-user-roles] determines the Tailscale PAM role they receive. Tailscale PAM has three roles: Admin, Read Only, and Client Access Only. Tailscale roles map to Tailscale PAM roles as follows:

| Tailscale role                                 | Tailscale PAM role |
| ---------------------------------------------- | ------------------ |
| [Owner][docs-user-roles-owner]                 | Admin              |
| [Admin][docs-user-roles-admin]                 | Admin              |
| [Member][docs-user-roles-member]               | Client Access Only |
| [Billing admin][docs-user-roles-billing-admin] | Client Access Only |
| [IT admin][docs-user-roles-it-admin]           | Admin              |
| [Network admin][docs-user-roles-network-admin] | Read Only          |
| [Auditor][docs-user-roles-auditor]             | Read Only          |

Because a user's Tailscale PAM role is derived from their Tailscale role, changing that role in the Tailscale admin console updates their Tailscale PAM role automatically.

## Tailscale PAM roles

The following provides information about the Tailscale PAM roles:

* Admin: This role grants full privileges for Tailscale PAM management, including user, group, and service account management as well as the ability to modify all configuration and settings.
* Client Access Only: This role has no privileges for Tailscale PAM management. Assign this role to users who will only be clients of services in your tailnet. Access to services is managed through the tailnet policy file. Adding a user with this role to your tailnet is not enough to grant the user access to a service as a client. A user or service account must be referenced in a grant attached to the desired service for them to have access to the service.
* Read Only: This role has read privileges for the Tailscale PAM configuration, but no write privileges.

## Tailscale client

The [Tailscale client][co-download] offers a modern graphical user interface (GUI) for end-users, streamlining the process of connecting to services and discovering available services. In a single action, users can securely access any service for which they have permission, including servers, databases, web applications, desktops, and Kubernetes clusters.
