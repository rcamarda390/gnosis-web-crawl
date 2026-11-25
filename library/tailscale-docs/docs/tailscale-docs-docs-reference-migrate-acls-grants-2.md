---
title: "Migrate from ACLs to grants: Structural mapping between ACLs and grants"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/migrate-acls-grants.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Migrate from ACLs to grants: Structural mapping between ACLs and grants."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-migrate-acls-grants.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-migrate-acls-grants-3.md
---

# Migrate from ACLs to grants

> Source: https://tailscale.com/docs/reference/migrate-acls-grants.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate from ACLs to grants: Structural mapping between ACLs and grants.

## Structural mapping between ACLs and grants

The following table outlines the mapping between the ACLs and grants structure to help visualize the conversion process.

| ACLs element                           | Grants element                   | Notes                                      |
| :------------------------------------- | :------------------------------- | :----------------------------------------- |
| "acls": [...]                        | "grants": [...]                | Top-level array changes name               |
| "action": "accept"                   | *Removed*                        | Implied in grants format                   |
| "src": [...]                         | "src": [...]                   | Source principals remain the same          |
| "dst": [...]                         | "dst": [...] and "ip": [...] | Destination principals and ports separated |
| Port in destination: "tag:server:80" | Port in "ip" field: "80"     | Port specification moves to IP field       |
| "proto": "tcp"                       | Part of "ip" field: "tcp:80" | Protocol embedded in IP field              |
| "srcPosture": [...]                  | "srcPosture": [...]            | Same in both formats                       |
| *Not available*                        | "app": {...}                   | New field for application capabilities     |
| *Not available*                        | "via": [...]                   | New field for routing control              |

This structural mapping provides a foundation for the systematic conversion process that follows.

## Basic migration patterns

The process of converting ACLs to grants follows some patterns that you can apply systematically to your tailnet policy file. This section outlines the basic conversion steps with practical examples.

The fundamental pattern for converting a standard ACL entry to a grant is to reorganize the components while maintaining the same access permissions.

1. Remove the action field.
2. Combine port specifications from destination with protocols from the proto field into the ip field.

In an ACL, you typically have a structure such as:

```json
"acls": [
  {
    "action": "accept",
    "src": ["group:eng"],
    "dst": ["tag:web-server:443"],
    "proto": "tcp",
  }
]
```

When converting to a grant, you'll reorganize this into:

```json
"grants": [
  {
    "src": ["group:eng"],
    "dst": ["tag:web-server"],
    "ip": ["tcp:443"],
  }
]
```

Key differences: the grant removes the action field, as it's implied in grants, and moves the port specification from the dst field to a separate ip field. This separation makes the policy more readable and easier to maintain, especially when dealing with multiple ports or protocols.

> Tip:
>
> If the ACL doesn't specify the protocol, you don't need to specify it in the grant.

For ACLs that specify multiple ports:

```json
"acls": [
  {
    "action": "accept",
    "src": ["group:eng"],
    "dst": ["tag:web-server:80", "tag:web-server:22"],
  }
]
```

Becomes:

```json
"grants": [
  {
    "src": ["group:eng"],
    "dst": ["tag:web-server"],
    "ip": ["80", "22"]
  }
]
```

However, if the original destination (dst field) targeted two different [tags][docs-tags], you must create two grants⎯one for each tag.

```json
"acls": [
  {
    "action": "accept",
    "src": ["group:eng"],
    "dst": ["tag:web-server:80", "tag:dev-server:22"],
  }
]
```

Becomes:

## Basic migration patterns (cont. 1)

```json
"grants": [
  {
    "src": ["group:eng"],
    "dst": ["tag:web-server"],
    "ip": ["80"]
  },
  {
    "src": ["group:eng"],
    "dst": ["tag:dev-server"],
    "ip": ["22"]
  }
]
```

If you were to convert this ACL into a single grant, it would allow port 80 and port 22 for both the dev-server and web-server tags, which is a different permission outcome than the original ACL.
