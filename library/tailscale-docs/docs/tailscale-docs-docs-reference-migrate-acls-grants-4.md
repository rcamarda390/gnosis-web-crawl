---
title: "Migrate from ACLs to grants: Migration scenarios"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/migrate-acls-grants.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Migrate from ACLs to grants: Migration scenarios."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-migrate-acls-grants.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-migrate-acls-grants-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-migrate-acls-grants-5.md
---

# Migrate from ACLs to grants

> Source: https://tailscale.com/docs/reference/migrate-acls-grants.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate from ACLs to grants: Migration scenarios.

## Migration scenarios

Beyond the basic patterns, you might encounter more complex ACL configurations that require special attention during migration. This section explores these scenarios and provides guidance on converting them to grants.

### Wildcards

When dealing with ACLs that use wildcard ports or protocol (*) specifications, the conversion to grants follows specific rules. For example, an ACL that permits access to all ports:

```json
"acls": [
  {
    "action": "accept",
    "src": ["group:prod"],
    "dst": ["tag:database:*"],
  }
]
```

Converts to:

```json
"grants": [
  {
    "src": ["group:prod"],
    "dst": ["tag:database"],
    "ip": ["*"],
  }
]
```

### IP address ranges and CIDR notations

For ACLs that use IP address ranges or [CIDR notation][xt-wiki-cidr], the conversion is similar, but you must be careful about how you structure the dst and ip fields. In grants, the CIDR notation stays in the dst field, while protocol and port specifications move to the ip field:

```json
"acls": [
  {
    "action": "accept",
    "src": ["group:devops"],
    "dst": ["192.0.2.0/24:22"],
    "proto": ["tcp"],
  }
]
```

Becomes:

```json
"grants": [
  {
    "src": ["group:devops"],
    "dst": ["192.0.2.0/24"],
    "ip": ["tcp:22"],
  }
]
```

### Autogroups

If you've been using [autogroup selectors][docs-targets-autogroups] such as autogroup:member or autogroup:self in your ACLs, these convert directly to grants without any special handling:

```json
"acls": [
  {
    "action": "accept",
    "src": ["autogroup:member"],
    "dst": ["autogroup:self:*"],
  }
]
```

Becomes:

```json
"grants": [
  {
    "src": ["autogroup:member"],
    "dst": ["autogroup:self"],
    "ip": ["*"],
  }
]
```

## SSH rules

[Tailscale SSH][docs-tailscale-ssh] uses a separate section in the policy file (ssh), separate from both ACLs and grants. During your migration, maintain these SSH rules in their original format.

## Testing your migration

You can write access control [tests][docs-tests] in the tailnet policy file to ensure that your migrated policies grant the expected access.

You can also use the Preview rules tab in the admin console editor. When you modify your tailnet policy file through the Tailscale admin console, you can preview the changes before applying them to check if the policies grant the expected access.

## Best practices for grant management

As you transition to grants and begin managing your policy in this new format, following these best practices will help ensure a smooth and maintainable access control system.

* Organize your grants logically, grouping related permissions together and using comments to explain the purpose of each section.
* Consider implementing a staged migration approach, particularly for larger organizations. Start by converting your most basic ACLs to grants, then gradually migrate more complex rules, adding application capabilities as the final step. This phased approach reduces risk and makes it easier to identify and resolve any issues that arise during the migration.
* Document your grant structure and the reasoning behind it, especially for application layer capabilities. This documentation will be valuable for onboarding new team members who need to understand or modify the policy.
