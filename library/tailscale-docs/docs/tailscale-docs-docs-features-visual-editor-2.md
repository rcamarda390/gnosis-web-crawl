---
title: "Visual policy editor: Groups"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/visual-editor.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Visual policy editor: Groups."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-visual-editor.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-visual-editor-3.md
---

# Visual policy editor

> Source: https://tailscale.com/docs/features/visual-editor.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Visual policy editor: Groups.

## Groups

[Groups][docs-targets] let you organize users into logical groups for access control management. There are three types of groups: user-defined groups, synced groups from your identity provider, and built-in autogroups.

[Manage groups using the visual editor][docs-visual-editor-reference-groups].

## Tags

[Tags][docs-tags] provide a way to authenticate and organize non-user devices like servers into functional groups for use in access control policies.

[Manage tags using the visual editor][docs-visual-editor-reference-tags].

## IP sets

[IP sets][docs-policy-syntax-ipsets] let you create collections of IP addresses, hosts, and subnets to use in access control policies.

[Manage IP sets using the visual editor][docs-visual-editor-reference-ip-sets].

## Hosts

[Hosts][docs-policy-syntax-hosts] are a way to create friendly names for IP addresses and CIDR ranges to improve policy readability by replacing numeric addresses with meaningful identifiers.

[Manage hosts using the visual editor][docs-visual-editor-reference-hosts].

## Node attributes

[Node attributes][docs-policy-syntax-nodeattrs] let you apply settings and attributes to device to do things like control feature availability and device behavior across your tailnet.

[Manage node attributes using the visual editor][docs-visual-editor-reference-node-attributes].

## Device posture

[Device posture][docs-device-posture] rules let you specify the requirements a device must meet before it can access sensitive resources.

[Manage device posture rules using the visual editor][docs-visual-editor-reference-device-posture].

## Auto approvers

[Auto approvers][docs-policy-syntax-autoapprovers] let you create policies to pre-approve specific operations for devices, such as advertising subnet routes or exit nodes, without manual intervention.

[Manage auto approvers using the visual editor][docs-visual-editor-reference-auto-approvers].

## Tests

[Tests][docs-policy-syntax-tests] validate that access control changes meet expected behavior before saving.

[Manage tests using the visual editor][docs-visual-editor-reference-tests].

## Data synchronization

Changes in the visual editor immediately sync to the JSON editor after you save them. This bidirectional synchronization ensures consistency regardless of which editor you use.

GitOps mode prevents modifications to maintain version control as the source of truth. In this mode, use the visual editor to preview and validate changes before committing them to your repository. The read-only mode indicates when GitOps manages your configuration. For GitOps implementation examples, refer to the documentation for [GitHub Actions][docs-gitops-acls-github], [GitLab CI][docs-gitops-acls-gitlab], and [Bitbucket][docs-gitops-acls-bitbucket].

> Note:
>
> When you use the visual editor, it automatically converts ACL syntax to grants syntax on the backend. Grants syntax supports all the same capabilities as ACL syntax with additional features like [route filtering][docs-via] and [app capabilities][docs-grants-app-capabilities]. Refer to [grants versus ACLs][docs-grants-vs-acls] for more information.

## Finding and filtering

All major sections include search fields that filter content in real time. Search works across every visible column in a section. You can find configurations using any identifying information without switching search modes.

The dropdown list arrow in search fields provides additional filtering options:

* Filter by user, group, device, or tag.
* Search by port or IP address.
* Apply multiple filters simultaneously.

Real-time filtering helps manage large policy files efficiently. Type any part of a configuration to display only matching items. This approach eliminates manual scrolling through hundreds of entries.
