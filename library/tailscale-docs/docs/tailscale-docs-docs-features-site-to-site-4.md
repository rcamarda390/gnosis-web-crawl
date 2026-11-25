---
title: "Site-to-site networking: Step 4: Update tailnet access control policies"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/site-to-site.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Site-to-site networking: Step 4: Update tailnet access control policies."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-site-to-site.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-site-to-site-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-site-to-site-5.md
---

# Site-to-site networking

> Source: https://tailscale.com/docs/features/site-to-site.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Site-to-site networking: Step 4: Update tailnet access control policies.

## Step 4: Update tailnet access control policies

You must update the [access control policies][docs-access-control] for your tailnet to allow communication between the subnets by creating access rules ([grants][docs-grants]) to permit the subnets to connect.

You can do this from the [Access controls](https://console.tailscale.com/admin/acls) page of the admin console using either the [visual editor][docs-visual-editor] or the JSON editor.

The following examples permit all traffic between the subnets.

#### JSON editor

To use the JSON editor to create access rules between the subnets, you must create two access rules: one for each direction of traffic between the subnets.

1. Open the [Access controls](https://console.tailscale.com/admin/acls/file) page of the admin console.
2. Select the JSON editor tab to update the tailnet policy file using JSON.
3. Locate the grants section of the policy file.
4. Add two access rules to the grants section of the policy file: one for each direction of traffic between the subnets.

The end result should look similar to the following example, which permits all traffic between two subnets. Replace <first-subnet-CIDR> and <second-subnet-CIDR> with the actual CIDR ranges of the subnets.

```json
{
  "grants": [
    {
      "src": [ <first-subnet-CIDR> ],
      "dst": [ <second-subnet-CIDR> ],
      "ip": ["*"]
    },
    {
      "src": [ <second-subnet-CIDR> ],
      "dst": [ <first-subnet-CIDR> ],
      "ip": ["*"]
    }
  ]
}
```

#### Visual editor

To use the [visual editor][docs-visual-editor] to create access rules between the subnets, you must create two access rules: one for each direction of traffic between the subnets.

## Step 4: Update tailnet access control policies (cont. 1)

1. Create an access rule to allow traffic from the first subnet to the second subnet:
   1. Open the [Access controls](https://console.tailscale.com/admin/acls/file) page of the admin console.
   2. Select the [Visual editor](https://console.tailscale.com/admin/acls/visual) tab.
   3. Select Add rule.
   4. In the Source field, enter the CIDR range of the first subnet.
   5. In the Destination field, enter the CIDR range of the second subnet.
   6. In the Port and protocol field, select All ports and protocols.
   7. (Optional) Add a descriptive note to the access rule to help you identify it later.
   8. Select Save grant.
2. Create an access rule to allow traffic from the second subnet to the first subnet:
   1. Open the [Access controls](https://console.tailscale.com/admin/acls/file) page of the admin console.
   2. Select the [Visual editor](https://console.tailscale.com/admin/acls/visual) tab.
   3. Select Add rule.
   4. In the Source field, enter the CIDR range of the second subnet.
   5. In the Destination field, enter the CIDR range of the first subnet.
   6. In the Port and protocol field, select All ports and protocols.
   7. (Optional) Add a descriptive note to the access rule to help you identify it later.
   8. Select Save grant.

This creates two access rules using the grants syntax. They apply immediately as soon as you save them.
