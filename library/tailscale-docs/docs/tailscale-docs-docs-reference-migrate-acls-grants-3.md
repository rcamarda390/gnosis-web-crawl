---
title: "Migrate from ACLs to grants: Convert ACLs to grants using the admin console"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/migrate-acls-grants.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Migrate from ACLs to grants: Convert ACLs to grants using the admin console."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-migrate-acls-grants.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-migrate-acls-grants-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-migrate-acls-grants-4.md
---

# Migrate from ACLs to grants

> Source: https://tailscale.com/docs/reference/migrate-acls-grants.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate from ACLs to grants: Convert ACLs to grants using the admin console.

## Convert ACLs to grants using the admin console

The admin console includes a Convert to grants button next to the JSON editor that automatically converts your entire acls section to equivalent grants entries.

1. Go to the [Access controls](https://console.tailscale.com/admin/acls) page of the admin console.
2. Select JSON editor.
3. Under Convert ACLs to grants, select Convert to grants.
4. Review the converted grants in the editor. The conversion removes the acls section and replaces it with an equivalent grants section.
5. Select Save to apply the changes.

The Convert to grants button is always visible in the JSON editor but is disabled when your tailnet policy file does not contain an acls section.

> Warning:
>
> The conversion takes effect in the editor immediately with no confirmation dialog. Review the converted grants before saving. Tailscale logs all tailnet policy file changes in the [configuration audit logs][docs-audit-logging], which lets you revert changes.

## Manually convert ACLs to grants

This section outlines a step-by-step process for manually converting your ACLs to grants, with considerations for different scenarios that might add complexity.

> Tip:
>
> Tailscale logs all tailnet policy file changes in the [configuration audit logs][docs-audit-logging], which lets you revert changes.

First, identify all ACL entries in your tailnet policy file and categorize them by their function or the resources they protect. This organization will help you convert related entries together and maintain a coherent structure in your grants.

For each ACL entry, follow this conversion process:

1. Create a new grant object with a src array containing the values from the ACLs src array.
2. Create a dst array in the grant object.
3. Create an ip array in the grant object.
4. For each entry in the ACLs dst array:
   1. Split the entry on the colon (:) to separate the destination and ports.
   2. Add the destination (part before the colon) to the dst array.
   3. If the ACL rule has a proto field, add that protocol to the ports from the dst field (for example, "tcp:80", "tcp:443").
   4. If no proto field is specified, don't use a protocol prefix.
   5. Add the resulting protocol string to the ip array.
5. If the ACL rule has a srcPosture array, copy it directly to the grant object.

If multiple destinations in a single ACL rule have different port requirements, create separate grant rules for each destination to maintain clear and specific permissions.

For complex policies, consider a phased approach by converting one section or functional area at a time. This incremental strategy reduces risk and makes it easier to identify and resolve any issues that arise during the migration.

After converting all ACLs to grants, review the entire tailnet policy file for consistency and completeness. Check that all necessary permissions have been preserved and that the resulting grants structure is logical and maintainable.
