---
title: "What is Tailscale PAM?: Requirements"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/privileged-access-management/what-is-tailscale-pam.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use What is Tailscale PAM?: Requirements."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-privileged-access-management-what-is-tailscale-pam.md
---

# What is Tailscale PAM?

> Source: https://tailscale.com/docs/privileged-access-management/what-is-tailscale-pam.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use What is Tailscale PAM?: Requirements.

## Requirements

Before setting up Tailscale PAM, confirm you have the following:

* A tailnet. If you do not have a tailnet, [sign up](https://login.tailscale.com/start).
* A Tailscale account with [Owner, Admin, or IT admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) permissions, so you can use the Tailscale admin console to enable Tailscale PAM for your tailnet.

## Get started

If you want to try Tailscale PAM for free, [join the waitlist][co-pam-waitlist]. If you want to learn more about Tailscale PAM for your organization, contact [Tailscale Sales][co-contact-sales-border0].

Once you have access to Tailscale PAM, refer to [Get started with Tailscale PAM][docs-pam-get-started].

## Common scenarios

The following sections describe common tasks related to providing privileged access.

* SSH into Linux servers without shared keys: Let an engineer connect to servers through Tailscale PAM using their Tailscale identity. Each session is authorized, logged, and available as a recording to replay.
* Grant database access to an on-call engineer: Issue time-bound, identity-based access to a production database without distributing credentials. Revoke automatically when the session ends.
* Control access to Kubernetes clusters: Apply application-aware policies to kubectl operations so a user can run only the commands and reach only the resources their role permits.
* Onboard a new team member: Add a user to your identity provider and automatically provision access to applications and services based on group membership. No per-app provisioning and no shared credentials.
* Connect to a home lab or self-hosted service: Reach private resources securely without exposing them publicly, modifying firewalls, or running a traditional VPN.
* Produce a compliance-ready audit trail: Hand auditors identity-based [session logs][docs-session-logs] and recordings showing who accessed a resource, when it was accessed, and what they did.

## Resources

* For information about the Tailscale PAM architecture, refer to [Tailscale PAM architecture and core concepts][docs-pam-architecture-and-concepts].
* For information about using Tailscale PAM for your tailnet, refer to [Getting started with Tailscale PAM][docs-pam-get-started].
* For information about accessing resources in your tailnet, refer to [Tailscale PAM how-to guides][docs-pam-how-to].

[co-contact-sales-border0]: /contact/sales-border0

[co-pam-waitlist]: /pam-selfserve-waitlist

[docs-pam-architecture-and-concepts]: /docs/privileged-access-management/architecture-and-concepts

[docs-pam-get-started]: /docs/privileged-access-management/get-started

[docs-pam-how-to]: /docs/privileged-access-management/how-to

[docs-session-logs]: /docs/privileged-access-management/session-logs

[docs-tailscale-identity]: /docs/concepts/tailscale-identity

[docs-wireguard]: /docs/concepts/wireguard

[ln-polp]: /learn/principle-of-least-privilege
