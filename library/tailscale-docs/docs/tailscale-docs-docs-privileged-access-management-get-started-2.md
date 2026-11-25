---
title: "Get started with Tailscale PAM: Step 3: Define a PAM service"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/privileged-access-management/get-started.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Get started with Tailscale PAM: Step 3: Define a PAM service."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-privileged-access-management-get-started.md
---

# Get started with Tailscale PAM

> Source: https://tailscale.com/docs/privileged-access-management/get-started.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Get started with Tailscale PAM: Step 3: Define a PAM service.

## Step 3: Define a PAM service

You can now use Tailscale PAM to create secure access to resources in your networks. The resources that you secure are referred to as PAM services. Tailscale PAM uses the PAM connector to securely proxy sessions to PAM services.

For an example, use Tailscale's sandbox server. In this example, you can use Secure Shell (SSH):

1. Open the [Services](https://console.tailscale.com/admin/services) page of the Tailscale admin console.
2. Select Add service.
3. Select PAM service.
4. Select Secure Shell - Standard Shell.
5. On the right, select Use Tailscale sandbox server.
6. Select the PAM connector that you created.
7. Select Continue.
8. Select Save, as the username and password are already filled in.

## Step 4: Access a service

Once you create a service, members of your tailnet have two ways to access the service:

* They can [download the Tailscale client][co-download] and join their device to your tailnet.
* They can use a browser by accessing <https://my.tailscale.com>. This is the web-based client for PAM service access and does not require any downloads. When prompted, members of your tailnet can log in with the same account they use for Tailscale.

Once logged in to either the Tailscale desktop client or the browser client, members of your tailnet can access the services that you configured for them.

## Next steps

Explore the following resources on the Tailscale PAM site.

Configure your own PAM Services:

* [Access a database][docs-pam-access-database]
* [Access an HTTP service][docs-pam-access-http-service]
* [Access an SSH server (or shell)][docs-pam-access-ssh]

Learn more about Tailscale PAM:

* [Understand the Tailscale PAM architecture and core concepts][docs-pam-architecture-and-concepts] to get the most out of Tailscale PAM.
* [Get full visibility][docs-pam-sessions] into Tailscale PAM connections. Not just IP addresses and ports, but the full context behind who did what and when.
* [Use secret stores][docs-pam-manage-secrets] to securely store your upstream credentials when configuring services.
* [Configure policies][docs-pam-policies] to define granular access rules.

[co-contact-sales-border0]: /contact/sales-border0

[co-download]: /download

[co-pam-waitlist]: /pam-selfserve-waitlist

[docs-pam-access-database]: /docs/privileged-access-management/how-to/access-database

[docs-pam-access-http-service]: /docs/privileged-access-management/how-to/access-http-service

[docs-pam-access-ssh]: /docs/privileged-access-management/how-to/access-ssh

[docs-pam-architecture-and-concepts]: /docs/privileged-access-management/architecture-and-concepts

[docs-pam-connectors-install]: /docs/privileged-access-management/connectors/install

[docs-pam-manage-secrets]: /docs/privileged-access-management/how-to/manage-secrets

[docs-pam-policies]: /docs/privileged-access-management/how-to/control-access

[docs-pam-sessions]: /docs/privileged-access-management/session-logs

[docs-pam-what-is-tailscale-pam]: /docs/privileged-access-management/what-is-tailscale-pam
