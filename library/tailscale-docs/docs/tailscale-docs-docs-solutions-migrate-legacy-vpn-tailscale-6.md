---
title: "Migrate from a legacy VPN to Tailscale: Restrict access based on user role and purpose (cont. 3)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/migrate-legacy-vpn-tailscale.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Migrate from a legacy VPN to Tailscale: Restrict access based on user role and purpose (cont. 3)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-migrate-legacy-vpn-tailscale.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-migrate-legacy-vpn-tailscale-5.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-migrate-legacy-vpn-tailscale-7.md
---

# Migrate from a legacy VPN to Tailscale

> Source: https://tailscale.com/docs/solutions/migrate-legacy-vpn-tailscale.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate from a legacy VPN to Tailscale: Restrict access based on user role and purpose (cont. 3).

## Restrict access based on user role and purpose (cont. 3)

   ```json {10-19}
     // All employees can access devices tagged with tag:internal
     {
       "src": ["autogroup:member"],
       "dst": ["tag:internal"],
       "ip":  ["*"]
     }

   ],

     "tagOwners": {
       // Users who are Tailscale admins can apply the tag tag:engineering
       "tag:engineering": ["autogroup:admin"],
       // Users who are Tailscale admins can apply the tag tag:finance
       "tag:finance": ["autogroup:admin"],
       // Users who are Tailscale admins can apply the tag tag:legal
       "tag:legal": ["autogroup:admin"],
       // Users who are Tailscale admins can apply the tag tag:internal
       "tag:internal": ["autogroup:admin"]
     }
   }
   ```

   Now any [Admin][docs-user-roles-admin] in your tailnet can apply the tags to devices.

7. The following shows the entire tailnet policy file:

## Restrict access based on user role and purpose (cont. 4)

   ```json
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

     "tagOwners": {
       // Users who are Tailscale admins can apply the tag tag:engineering
       "tag:engineering": ["autogroup:admin"],
       // Users who are Tailscale admins can apply the tag tag:finance
       "tag:finance": ["autogroup:admin"],
       // Users who are Tailscale admins can apply the tag tag:legal
       "tag:legal": ["autogroup:admin"],
       // Users who are Tailscale admins can apply the tag tag:internal
       "tag:internal": ["autogroup:admin"]
     }
   }
   ```

   \[Missing snippet: visual\_policy\_editor.mdx]

8. Select Save.

Now that you have defined tags for your tailnet, set up a device with the tag named tag:engineering.

## Restrict access based on user role and purpose (cont. 5)

1. Add a new device to your tailnet, as done in the [Add a second device to your tailnet][ar-add-second-device] section.

2. Open the [Machines](https://console.tailscale.com/admin/machines) page of the admin console.

3. Select the machine that you added to your tailnet.

4. Select the  menu.

5. Select Edit ACL tags.

6. Select Add tags.

7. Select the tag tag:engineering.

Add a tag to a device.

8. Select Save.

You have now set up identity-first networking based on purpose for your tailnet. For example, any member of the group:engineering group can access this device because the policy permits it. Anyone outside of the group:engineering cannot access the device.

In addition to tagging a device by using the admin console, you can tag devices using the Tailscale CLI and the Tailscale API.

For additional information about access control within Tailscale, refer to [Manage access][docs-manage].

Now that you have explored access control, move on to DNS configuration.
