---
title: "Deployment checklist"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/deployment-checklist.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Deployment checklist."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-deployment-checklist-2.md
---

# Deployment checklist

> Source: https://tailscale.com/docs/reference/deployment-checklist.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Deployment checklist.

Last validated Jan 5, 2026

There are a number of topics to consider for a successful and scalable Tailscale deployment beyond configuration of individual devices and [access controls][docs-access-control]. This topic details some of the less obvious, but still important, concerns for using and deploying Tailscale at scale. You can use this topic as your Tailscale deployment checklist.

## Support

* Internal support—provide documentation to your users on how to get internal support within your organization. Refer to [end-user client configuration][ar-end-user-client-configuration] for ways to customize the Tailscale client to help with this.
* Tailscale support—document how and when to [contact Tailscale support][co-contact-support] in internal documentation. Also include relevant departments (for example, IT help desk or production operations teams) and instructions to ask end-users to generate a [bug report][docs-bug-report] when reporting issues internally and share the bug report identifier when contacting Tailscale support.

## Stay up-to-date on Tailscale news

* Subscribe to the Tailscale [newsletter][xt-newsletter] and [blog][bl-blog-newsletter] to stay up-to-date on general Tailscale news. Use email addresses that go to a group of users rather than a single individual.
* Subscribe to the Tailscale [changelog][co-changelog] RSS feed to stay up-to-date on client and service changes.
* Subscribe to the Tailscale [security bulletins][co-security-bulletins] RSS feed to stay up-to-date on security notifications.

### Organization notifications

* Set [contact preferences](https://console.tailscale.com/admin/settings/contact-preferences) to receive email notifications regarding account, configuration, and security updates. Use email addresses that go to a group of users rather than a single individual.

## Production best practices

* Understand how Tailscale and customers [share security responsibilities][docs-shared-responsibility].
* Implement [production best practices][docs-production-best-practices] related to [security][docs-security-hardening], [performance][docs-performance-best-practices], and specific providers.
* Understand [direct vs relayed connections][docs-connection-types] and which [firewall ports to open][docs-firewall-ports], if any, to get the best performance from in your environment.

## Tailnet management

The following sections detail how to manage your Tailscale network (known as a tailnet) at scale.

### General settings

* Configure [tailnet](https://console.tailscale.com/admin/settings/general), [user management](https://console.tailscale.com/admin/settings/user-management), and [device management](https://console.tailscale.com/admin/settings/device-management) settings per your organization's needs and security policies.
* Manage your tailnet settings (such as device approval and key duration, DNS settings, log streaming and posture integrations, and more) with [infrastructure-as-code][docs-infrastructure-as-code] and [GitOps][docs-gitops-acls] to have an audit trail of changes to Tailscale access controls and configuration in your version control system with peer review of changes.

### Tailnet policy file management

* Manage your tailnet policy file (which includes access control policies, tags, and other settings) with [infrastructure-as-code][docs-infrastructure-as-code] and [GitOps][docs-gitops-acls]. This provides an audit trail of changes to Tailscale access controls and configuration in your version control system with peer review of changes.
* Review [common patterns for tag names][docs-tags-common-tag-names] and implement consistent tags that represent access patterns and network segments for your devices.
