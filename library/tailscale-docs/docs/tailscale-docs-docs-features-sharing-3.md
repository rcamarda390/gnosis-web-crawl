---
title: "Share your machines with other users: Sharing and access control policies"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/sharing.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Share your machines with other users: Sharing and access control policies."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-sharing.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-sharing-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-sharing-4.md
---

# Share your machines with other users

> Source: https://tailscale.com/docs/features/sharing.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Share your machines with other users: Sharing and access control policies.

## Sharing and access control policies

When a user accepts a share, the user can make outbound requests to the shared machine, which will adhere to any [access control policies][docs-access-control] defined in the tailnet that owns the shared machine.

By default, the shared machine is quarantined and cannot make outbound requests to the user's machines. However, it's possible to "mutually share" machines, allowing the machines to make outbound connections to each other.

For example, if you have workstation-1 (owned by example-company-tailnet) and workstation-2 (owned by sam@example.com) and you want workstation-1 and workstation-2 to have access to each other, you would:

1. Share workstation-1 with alice@example.com.
2. Share workstation-2 with alice@example-company.com.

If you're [having trouble connecting to a shared machine][ar-troubleshooting], review your tailnet policy file for rules that might be blocking access.

To write [access rules][docs-policy-syntax-access-rules] that apply to a shared machine, you can use the email address of the recipient. For example, if you invite alice@example.com to share a machine at 100.74.78.2, you can give Alice access to a particular host.

```json
"grants": [
  {
    "src": ["group:admins"],
    "dst": ["*"],
    "ip": ["*"]
  },
  {
    "src": ["alice@example.com"],
    "dst": ["100.74.78.2"],
    "ip": ["*"]
  }
]
```

\[Missing snippet: visual\_policy\_editor.mdx]

> Warning:
>
> Be careful of rules like "src": ["*"], which apply to everyone who has access to your tailnet, including invited users. Consider making a group that includes all your tailnet users instead of *.

You can also write access rules by using the special autogroup:shared group. This group automatically includes all users invited to your tailnet, and lets you write rules without knowing email addresses in advance.

For example, to restrict invited users to only access web server ports 80 and 443, you can write a rule like:

## Sharing and access control policies (cont. 1)

```json
"grants": [
  // Admins can access everything in the tailnet.
  {
    "src": ["group:admins"],
    "dst": ["*"],
    "ip": ["*"]
  },
  // Shared users can only access port 80 and 443 of machines they are invited to.
  {
    "src": ["autogroup:shared"],
    "dst": ["*"],
    "ip": ["80", "443"]
  }
]
```

\[Missing snippet: visual\_policy\_editor.mdx]

Remember: invited users are only able to access machines you've invited them to share. Access rules further limit what they can access. Although the rule *:80,443 seems like it lets users access all machines, it only further restricts their access to the ports we've specified.

Sharing does not expose [tag][docs-tags] to the other tailnet. All tag information is stripped and cannot be used in the tailnet policy file of the other tailnet.

## Sharing and Subnets (subnet routers)

Shared machines do not advertise [subnets][docs-subnets] to the tailnets they're shared into, while [inviting][docs-invite-any-user] external users into your tailnet will give them access to subnet routers.

## Sharing and Exit Nodes

Sharing an [exit node][docs-exit-nodes] exposes it to the other tailnet.

To share an exit node, use the following sequence:

1. [Advertise the machine as an exit node][docs-exit-nodes-advertise-exit-node].

2. If you are not using [autoApprovers][docs-policy-syntax-autoapprovers], [allow the exit node from the admin console][docs-exit-nodes-allow-exit-node].

3. Share the machine per the instructions above, allowing the recipient to use it as an exit node. Ensure the Allow use as an exit node option is checked.

If a [user is deleted][docs-remove-team-members], the shared machines they manage will be deleted. If a user is suspended, the shared machines they manage will not be able to connect to other machines.

## Sharing and suspended or deleted users

When you [delete a user][docs-remove-team-members], it also deletes the shared machines they manage. If you suspend a user, Tailscale prevents the shared machines they manage from connecting to other machines.
