---
title: "Visual policy editor reference: Add an SSH rule"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/visual-editor.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Visual policy editor reference: Add an SSH rule."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-visual-editor.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-visual-editor-3.md
---

# Visual policy editor reference

> Source: https://tailscale.com/docs/reference/visual-editor.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Visual policy editor reference: Add an SSH rule.

## Add an SSH rule

\[Missing snippet: tailscale\_ssh\_add.mdx]

#### Check mode best practices

Enable Check mode for rules that let humans start SSH connections. This adds an authentication layer that verifies user identity before granting access. The Check period determines how long connections remain authorized before requiring re-authentication. Setting appropriate Check period values balances security with user convenience.

For automated processes or service accounts, you might disable Check mode to prevent interruptions. However, these connections should have tightly scoped permissions and use [tag-based identities][docs-tags] rather than personal credentials.

## Edit an SSH rule

Edit SSH rule form showing fields for source, destination, destination users, and check mode settings.

\[Missing snippet: tailscale\_ssh\_edit.mdx]

## Delete an SSH rule

\[Missing snippet: tailscale\_ssh\_delete.mdx]

## Groups

Groups tab displaying User-defined groups section (empty) and Autogroups section showing built-in groups like autogroup:member (2 users), autogroup:owner (1 user), autogroup:admin (2 users), and various role-based autogroups with 0 members.

[Groups][docs-targets] organize users for simplified access control management. The Groups tab contains sections for user-defined groups, synced groups from identity providers, and built-in autogroups. Groups reduce policy complexity by letting you manage collections of users rather than individuals, making your policies more maintainable as your organization grows. For detailed information about group types and usage, refer to the [targets documentation][docs-targets].

## User-defined groups

Create and manage [custom user groups][docs-targets] to use in access control policies. Groups improve policy management by letting you reference collections of users rather than individuals. This abstraction makes policies more readable and reduces the maintenance burden when team membership changes.

> Warning:
>
> Changes to group membership immediately affect all policies referencing that group.

## Add a user-defined group

Create group form with fields for group name and members selection.

\[Missing snippet: user\_defined\_groups\_add.mdx]

## Edit a user-defined group

\[Missing snippet: user\_defined\_groups\_edit.mdx]

## Delete a user-defined group

\[Missing snippet: user\_defined\_groups\_delete.mdx]

## Synced groups

[Synced groups][docs-policy-syntax-synced-groups] automatically populate from your identity provider through SCIM integration. These groups are read-only in the visual editor. Membership changes must occur in your identity provider and syncs to Tailscale automatically. This integration ensures that your tailnet access control aligns with your organization's identity management processes. You can configure synced groups with your identity provider, including [Google SSO integration][docs-sso-google-sync].

The synchronization typically occurs within minutes of changes in your identity provider. You can reference synced groups in policies using the group: prefix followed by the group name from your identity provider.

## Autogroups

Tailscale offers built-in, dynamically generated groups called [autogroups][docs-targets-autogroups]. These groups automatically include users with specific roles or properties. Autogroups remove the need to manually maintain groups for role-based access control.
