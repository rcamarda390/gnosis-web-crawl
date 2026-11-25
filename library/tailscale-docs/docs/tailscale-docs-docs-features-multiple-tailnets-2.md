---
title: "Manage multiple tailnets: User and group provisioning"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/multiple-tailnets.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Manage multiple tailnets: User and group provisioning."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-multiple-tailnets.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-multiple-tailnets-3.md
---

# Manage multiple tailnets

> Source: https://tailscale.com/docs/features/multiple-tailnets.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage multiple tailnets: User and group provisioning.

## User and group provisioning

If you enable [group syncing][docs-provisioning] in any tailnet in your organization, you can reference those groups in [access control policies][docs-access-control] in each of your organization's tailnets.

If you need to make any changes to your provisioning settings, you can do so only from the original tailnet that enabled provisioning. All other tailnets will have a read-only access for the groups which they can reference in their [access control policies][docs-access-control].

> Note:
>
> Provisioned users are not yet synced across all your organization's tailnets. Users who are automatically provisioned to the original tailnet must still
> manually join other tailnets.

## Access control policy example

Control which groups can access which resources in each of [your tailnet's policy files][docs-tailnet-policy-file] tailnet-by-tailnet. Here's an example:

* In tailnet 1 allow group1@example.com to access tag:staging:443 resources, but not group2@example.com, with a [test][docs-acl-tests] to enforce this:

  ```json
  {
    "grants": [
      {
        // allow `group1` to access `tag:staging:443`
        "src": ["group1@example.com"],
        "dst": ["tag:staging"],
        "ip": ["443"]
      }
    ],
    "tests": [
      {
        // deny `group2` access to `tag:staging:443`
        "src": "group2@example.com",
        "deny": ["tag:staging:443"]
      }
    ]
  }
  ```

  \[Missing snippet: visual\_policy\_editor.mdx]

* In tailnet 2 allow group2@example.com to access tag:production:443 resources, but not group1@example.com, with a [test][docs-acl-tests] to enforce this:

  ```json
  {
    "grants": [
      {
        // allow `group2` to access `tag:production:443`
        "src": ["group2@example.com"],
        "dst": ["tag:production"],
        "ip": ["443"]
      }
    ],
    "tests": [
      {
        // deny `group1` access to `tag:production:443`
        "src": "group1@example.com",
        "deny": ["tag:production:443"]
      }
    ]
  }
  ```

  \[Missing snippet: visual\_policy\_editor.mdx]

## Unlist tailnets

If your organization has multiple tailnets, you may want to prevent users from seeing the tailnets that they have not joined. Unlisting a tailnet will hide it from users who have not joined it in the tailnet selector during login, though users can still join the tailnet by referencing it as a query parameter in the tailnet selector URL. To unlist a tailnet, contact your Account Executive or Solutions Engineer.

### Give users access to an unlisted tailnet

Users may still join an unlisted tailnet by adding the tailnet query parameter with the [tailnet ID][docs-tailnet-id] in a link to the tailnet selector. This will cause the unlisted tailnet to display in the tailnet selector UI.

For example, if you have an unlisted tailnet with the tailnet ID "T123456789CNTRL", a user can join the tailnet by adding the tailnet query parameter to the tailnet selector URI:

```
https://login.tailscale.com/switch-tailnet?tailnet=T123456789CNTRL
```
