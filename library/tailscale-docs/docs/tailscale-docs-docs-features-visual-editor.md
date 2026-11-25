---
title: "Visual policy editor"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/visual-editor.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Visual policy editor."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-visual-editor-2.md
---

# Visual policy editor

> Source: https://tailscale.com/docs/features/visual-editor.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Visual policy editor.

Last validated Mar 13, 2026

The visual policy editor is an alternative way to edit the [human JSON (HuJSON)][xt-gh-hujson] syntax of the tailnet policy file with an interactive graphical user interface. You can switch between the visual editor and the JSON editor anytime. Changes you make using the visual editor sync with the JSON editor when you save them.

You can use the visual policy editor for the following tailnet policy file features:

* Access control policies ([grants][docs-grants])
* [Tailscale SSH][docs-tailscale-ssh] access rules
* [Tests][docs-policy-syntax-tests] and [SSH Tests][docs-policy-syntax-tests-ssh]
* [Groups][docs-policy-syntax-groups]
* [Tags][docs-tags]
* [IP sets][docs-policy-syntax-ipsets]
* [Hosts][docs-policy-syntax-hosts]
* [Node attributes][docs-policy-syntax-nodeattrs]
* [Device posture][docs-device-posture-postures]
* [Auto approvers][docs-policy-syntax-autoapprovers]

> Note:
>
> To make changes to the [network policy options][docs-policy-syntax-network-options] of the tailnet policy (such as derpMap, disableIPv4, OneCGNATRoute, and randomizeClientPort) you must use the JSON editor.

The visual editor translates your configuration choices into the underlying HuJSON policy file format. You can switch between the visual editor and the JSON editor at any time to work with policies in the format that best suits your needs. The bidirectional synchronization ensures that changes in either editor immediately reflect in the other. For a comprehensive understanding of the underlying policy syntax, refer to [Tailscale's policy syntax documentation][docs-policy-syntax].

Go to the [Access controls](https://console.tailscale.com/admin/acls) page of the Tailscale admin console to access the visual editor. The editor displays with the Visual editor tab selected by default.

## Editor modes

The visual policy editor supports three distinct operating modes that serve different workflow preferences and requirements. Each mode maintains full compatibility with the underlying [policy file format][docs-policy-syntax] while offering different interaction patterns.

* Visual editor lets you manage policies interactively through a graphical user interface. All changes sync immediately with the underlying JSON representation. This mode works best when you need to make targeted changes to specific rules or when you're learning the policy syntax.
* JSON editor gives you direct access to the HuJSON policy file with syntax highlighting. This mode suits users who prefer working directly with code or need to make bulk changes. The JSON editor provides full control over policy structure and lets you use advanced features that might not yet have visual interfaces. The JSON editor also includes a Convert to grants button that automatically converts your acls section to equivalent [grants][docs-grants]. Refer to [Migrate from ACLs to grants][docs-migrate-acls-grants] for more information.
* GitOps mode is when you [manage your tailnet policy file through GitOps][docs-gitops]. In this mode, you can search, filter, and preview potential changes but cannot save modifications. Your version control system remains the single source of truth for policy changes. This mode ensures that all policy modifications go through your established review and approval processes.

> Warning:
>
> To prevent users from editing policies on the admin console when using GitOps, you must lock the editor. To do this, go to [Policy file management](https://console.tailscale.com/admin/settings/policy-file-management) > Lock editor, then enable Prevent edits in the admin console.

## General access rules

General access rules let you manage access between devices in your tailnet using [grants syntax][docs-grants].

[Manage general access rules using the visual editor][docs-visual-editor-reference-general-access-rules].

## Tailscale SSH

[Tailscale SSH rules][docs-tailscale-ssh] let you control SSH access to devices in your tailnet without managing SSH keys.

[Manage Tailscale SSH rules using the visual editor][docs-visual-editor-reference-tailscale-ssh].
