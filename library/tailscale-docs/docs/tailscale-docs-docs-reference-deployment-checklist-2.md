---
title: "Deployment checklist: User management"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/deployment-checklist.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Deployment checklist: User management."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-deployment-checklist.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-deployment-checklist-3.md
---

# Deployment checklist

> Source: https://tailscale.com/docs/reference/deployment-checklist.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Deployment checklist: User management.

## User management

The following sections detail how to manage users in your tailnet at scale, including user provisioning, role assignments, and authentication requirements.

### User and group provisioning

* Configure [System for Cross-domain Identity Management (SCIM)][ln-what-is-scim] with a supported provider to enable automatic [user and group provisioning][docs-user-group-provisioning].

### Tailscale-specific roles

* Transfer organization [ownership][docs-user-roles-owner] to an appropriate team member. Oftentimes, the person that created the tailnet is not who should be the owner long-term.
* Assign appropriate [Tailscale-specific roles][docs-user-roles] to team members based on their job function and responsibilities. Network admin, IT admin, and billing admin are common roles to assign.

## Device management

* Set a [custom authentication period][docs-key-expiry-custom-auth-period] to require users to re-authenticate with your identity provider per your company's security policies.
* Enable [device identity collection][docs-device-identity] to accurately identify devices in your tailnet.
* Set [default source posture rules][docs-device-posture-default-source-posture] to require minimum operating system and Tailscale client versions.

## EDR and MDM integrations

* Configure Tailscale with your [EDR and MDM tool][docs-device-posture-edr-and-mdm-integrations].
* Define [device posture conditions][docs-device-posture-conditions] based on the device attributes available from your EDR and MDM tools.

## End-user client configuration

* Deploy Tailscale client applications to end-users using a [mobile device management (MDM)][docs-mdm] solution.
* Enable [automatic client updates][docs-update-auto-updates] for end-user devices to ensure employee devices stay up-to-date.
* Configure end-user client applications using [system policies][docs-mdm-keys] through your MDM solution. Review the full list of system policies to determine which options are important to your organization. Some common system policies include:
  * Force client behavior end-users will depend on:
    * [Tailnet][docs-mdm-keys-tailnet] to set a suggested or required tailnet.
    * [UseTailscaleDNSSettings][docs-mdm-keys-use-tailscale-dns] to always or never apply Tailscale DNS configuration when the tunnel is connected.
    * [UseTailscaleSubnets][docs-mdm-keys-use-tailscale-subnets] to always or never accept subnets advertised by other devices in your tailnet.
    * [PostureChecking][docs-mdm-keys-posture-checking] to always or never gather device posture data.
  * Hide unused capabilities in the client menu such as:
    * [AdminConsole][docs-mdm-keys-hide-menu-item] to show or hide the Tailscale admin console menu.
    * [HiddenNetworkDevices][docs-mdm-keys-hide-network-devices] to show or hide one or more categories of devices in the Network Devices menu.
    * [ManageTailnetLock][docs-mdm-keys-tailnet-lock-settings] to show or hide the Manage Tailnet Lock menu.
    * [RunExitNode][docs-mdm-keys-exit-node-picker] to show or hide the Run as Exit Node menu.
  * Provide information for how to get support from Tailscale administrators or your IT team:
    * [ManagedByCaption][docs-mdm-keys-info-message] to specify a caption to be displayed in the Managed By section.
    * [ManagedByOrganizationName][docs-mdm-keys-org-name] to specify the name of the organization managing Tailscale, for instance "XYZ Corp IT."
    * [ManagedByURL][docs-mdm-keys-support-url] to specify a URL pointing to a help desk webpage or Slack channel.

## Server configuration

* Automate server deployments using [infrastructure-as-code][docs-infrastructure-as-code] to provision devices in a repeatable manner less susceptible to human error.

## Client metrics

* Collect [client metrics][docs-client-metrics] for use with your monitoring system from your subnet routers, exit nodes, app connectors, and other important devices.
