---
title: "Migrate from a legacy VPN to Tailscale: Configure access control to a device (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/migrate-legacy-vpn-tailscale.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Migrate from a legacy VPN to Tailscale: Configure access control to a device (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-migrate-legacy-vpn-tailscale.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-migrate-legacy-vpn-tailscale-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-migrate-legacy-vpn-tailscale-5.md
---

# Migrate from a legacy VPN to Tailscale

> Source: https://tailscale.com/docs/solutions/migrate-legacy-vpn-tailscale.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate from a legacy VPN to Tailscale: Configure access control to a device (cont. 1).

## Configure access control to a device (cont. 1)

* grants: The policy is based on grants, as opposed to the legacy (but still supported) access control lists (acls).
* src: An array of selectors that define the source of the grant. In this case, the array contains the autogroup:member [autogroup][docs-acl-syntax-autogroups], which grants access for any user who is a direct member of your tailnet.
* dst: An array of selectors that define the destination of the grant. In this case, the array contains the autogroup:self autogroup, which grants access for any user that is authenticated as the same user as the source.
* ip: An array of strings that define the network-layer capabilities to grant. In this case, the array contains *, which grants access to all ports on the destination.

For more information about the syntax shown in this policy, refer to [Grants][docs-grants].

You have now modified the tailnet policy file from the default. You're ready to customize it again to provide more granular access control.

## Restrict access based on user role and purpose

To let users access devices appropriate for their role and purpose, update your tailnet policy file to use additional controls. For example, configure your policy to support the following scenario:

* All employees can access devices considered for internal use, like a web server that lists company holidays.
* Members of the engineering team can access the devices intended for engineering use only.
* Members of the finance team can access the devices intended for finance use only.
* Members of the legal team can access the devices intended for legal use only.
* Your tailnet's admins (such as the IT team) can manage which devices are considered as internal, engineering, finance, or legal.

To designate a purpose for a device, Tailscale provides [tags][docs-tags], which let you manage access control for the device.

You define groups and tags directly in your tailnet policy file.

1. Open the [Access controls](https://console.tailscale.com/admin/acls) page of the admin console and make the View file tab the active tab.

2. Add a groups array, and add an entry to define each team and its members.

   ```json {2-9}
   {
     "groups": {
       // Alice and Frank are in group:engineering
       "group:engineering": ["alice@example.com", "frank@example.com"],
       // Bob and Dana are in group:finance
       "group:finance": ["bob@example.com", "dana@example.com"],
       // Carl is in group:legal
       "group:legal": ["carl@example.com"]
     },

     // All users can access their own devices.
     "grants": [
       {
         "src": ["autogroup:member"],
         "dst": ["autogroup:self"],
         "ip":  ["*"]
       },

     ]
   }
   ```
