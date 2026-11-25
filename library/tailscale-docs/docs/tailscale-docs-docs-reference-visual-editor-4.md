---
title: "Visual policy editor reference: Node attributes"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/visual-editor.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Visual policy editor reference: Node attributes."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-visual-editor.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-visual-editor-3.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-visual-editor-5.md
---

# Visual policy editor reference

> Source: https://tailscale.com/docs/reference/visual-editor.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Visual policy editor reference: Node attributes.

## Node attributes

Node attributes tab showing one attribute rule applying drive:share capability to all users and devices.

[Node attributes][docs-policy-syntax-nodeattrs] are device attributes and settings that you can use do things like control feature availability and device behavior across your tailnet. For example, you can use an attribute to enable [Tailscale Funnel][docs-funnel] or configure specialized behaviors without modifying individual device configurations.

Node attributes commonly enable features that extend device capabilities. Understanding these common patterns helps you implement similar configurations for your specific needs.

The funnel attribute lets devices use [Tailscale Funnel][docs-funnel] for public access. The mullvad attribute grants access to [Mullvad exit nodes][docs-mullvad-exit-nodes] for enhanced privacy. The drive:share and drive:access attributes enable [Taildrive][docs-taildrive] file sharing capabilities. The disable-ipv4 attribute disables IPv4 addressing for IPv6-only deployments.

Each attribute applies immediately to matching devices without requiring device reconfiguration or restart.

### Add a node attribute

Add node attribute form with fields for selecting targets and defining attributes or capabilities.

\[Missing snippet: node\_attributes\_add.mdx]

### Edit a node attribute

Edit node attribute form showing fields for modifying targets and attributes.

\[Missing snippet: node\_attributes\_edit.mdx]

### Delete a node attribute

\[Missing snippet: node\_attributes\_delete.mdx]

## Device posture

Device posture tab displaying posture:recent\_windows rule requiring node:os == windows and node:osVersion >= 11.

[Device posture][docs-device-posture] rules define the requirements a device must meet for access control policies to prevent non-compliant devices from accessing sensitive resources. Posture rules can check for conditions like OS version, disk encryption status, and the presence of specific security software. You can create custom posture checks to enforce your organization's security policies.

Posture checks run continuously, revoking access if devices fall out of compliance.

You can reference posture rules in the srcPosture field of access rules to enforce device compliance. Devices must meet all specified posture requirements to establish connections. Update posture definitions as security requirements evolve.

Posture enforcement happens at connection time and periodically during active connections. If a device falls out of compliance, existing connections end and new connections fail until the device meets requirements again.

### Add a posture rule

Add device posture rule form with fields for rule name and device attribute conditions.

\[Missing snippet: device\_posture\_add.mdx]

For integration with enterprise device management systems, refer to the documentation for [Intune][docs-intune], [Jamf Pro][docs-jamf-pro], [Iru][docs-kandji] (formerly Kandji), [1Password XAM (Kolide)][docs-kolide], and [SentinelOne][docs-sentinelone].

### Edit a device posture rule

Edit device posture rule form showing fields for modifying posture requirements and conditions.

\[Missing snippet: device\_posture\_edit.mdx]

### Delete device posture rules

\[Missing snippet: device\_posture\_delete.mdx]
