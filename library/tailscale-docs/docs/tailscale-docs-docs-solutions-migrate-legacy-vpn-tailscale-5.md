---
title: "Migrate from a legacy VPN to Tailscale: Restrict access based on user role and purpose (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/migrate-legacy-vpn-tailscale.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Migrate from a legacy VPN to Tailscale: Restrict access based on user role and purpose (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-migrate-legacy-vpn-tailscale.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-migrate-legacy-vpn-tailscale-4.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-migrate-legacy-vpn-tailscale-6.md
---

# Migrate from a legacy VPN to Tailscale

> Source: https://tailscale.com/docs/solutions/migrate-legacy-vpn-tailscale.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate from a legacy VPN to Tailscale: Restrict access based on user role and purpose (cont. 1).

## Restrict access based on user role and purpose (cont. 1)

   The [groups][docs-acl-syntax-groups] section lets you create groups of users, which you can use in access rules, instead of listing users out explicitly. This policy creates groups group:engineering, group:finance, and group:legal, and adds an array of users to each group. For example, group:engineering contains alice@example.com and frank@example.com as members.

3. Within the grants array, add grants for the engineering team:

   ```json {9-14}
     // All users can access their own devices.
     "grants": [
       {
         "src": ["autogroup:member"],
         "dst": ["autogroup:self"],
         "ip":  ["*"]
       },

       // Users in group:engineering can access devices tagged with tag:engineering
       {
         "src": ["group:engineering"],
         "dst": ["tag:engineering"],
         "ip":  ["*"]
       },
     ]
   ```

   The src is the previously created group:engineering group. The dst is the tag:engineering tag, which results in any member of the engineering team being able to access devices that contain the tag:engineering tag.

4. Also add grants for the finance and legal teams:

   ```json {16-28}
     // All users can access their own devices.
     "grants": [
       {
         "src": ["autogroup:member"],
         "dst": ["autogroup:self"],
         "ip":  ["*"]
       },

       // Users in group:engineering can access devices tagged with tag:engineering
       {
         "src": ["group:engineering"],
         "dst": ["tag:engineering"],
         "ip":  ["*"]
       },

       // Users in group:finance can access devices tagged with tag:finance
       {
         "src": ["group:finance"],
         "dst": ["tag:finance"],
         "ip":  ["*"]
       },

       // Users in group:legal can access devices tagged with tag:legal
       {
         "src": ["group:legal"],
         "dst": ["tag:legal"],
         "ip":  ["*"]
       },

     ]
   ```

5. Add a grant entry that grants all tailnet members access to devices tagged as tag:internal.

## Restrict access based on user role and purpose (cont. 2)

   ```json {30-35}
     // All users can access their own devices.
     "grants": [
       {
         "src": ["autogroup:member"],
         "dst": ["autogroup:self"],
         "ip":  ["*"]
       },

       // Users in group:engineering can access devices tagged with tag:engineering
       {
         "src": ["group:engineering"],
         "dst": ["tag:engineering"],
         "ip":  ["*"]
       },

       // Users in group:finance can access devices tagged with tag:finance
       {
         "src": ["group:finance"],
         "dst": ["tag:finance"],
         "ip":  ["*"]
       },

       // Users in group:legal can access devices tagged with tag:legal
       {
         "src": ["group:legal"],
         "dst": ["tag:legal"],
         "ip":  ["*"]
       },

       // All employees can access devices tagged with tag:internal
       {
         "src": ["autogroup:member"],
         "dst": ["tag:internal"],
         "ip":  ["*"]
       }

     ],
   ```

6. Below the grants array, but before the closing bracket of your tailnet policy file, define a tagOwners section. Within the tagOwners section, add an entry to define each tag and the members of your tailnet that can apply the tag to a device. For brevity of this example, make the autogroup:admin [autogroup][docs-acl-syntax-autogroups] the tag owner.
